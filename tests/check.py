"""Check the portable skills directory, optionally supplied as argv[1]."""
import copy
import json
import re
import sys
import unittest
import zipfile
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CUSTOM_ROOT = len(sys.argv) > 1 and not sys.argv[1].startswith("-")
ROOT = Path(sys.argv.pop(1)) if CUSTOM_ROOT else REPO_ROOT / "skills"
DIRECTOR = ROOT / "human-design"
PROFILES = DIRECTOR / "references" / "profiles"
VALID_METHODS = {
    "computed-style",
    "geometry",
    "source",
    "documentation",
    "screenshot",
    "page-text",
    "curatorial-text",
    "unavailable",
}
CSS_VALUE = re.compile(
    r"\d(?:px|r?em|r?lh|pt|p[ci]|mm|cm|in|[sld]?v[hw]|ch|ex|fr|ms|s)\b"
    r"|\d%|#[\da-f]{3,8}\b"
    r"|(?:rgba?|hsla?|oklch|oklab|lch|lab|color|color-mix|calc|clamp|minmax|var)\(",
    re.IGNORECASE,
)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def need(mapping, key, reason):
    require(isinstance(mapping, dict) and key in mapping, reason)
    return mapping[key]


def has_value(value):
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, dict)):
        return bool(value)
    return True


def parse_skill_frontmatter(text):
    require(text.startswith("---\n"), "SKILL.md missing frontmatter start")
    end = text.find("\n---", 4)
    require(end != -1, "SKILL.md missing frontmatter end")
    data = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        key, sep, val = line.partition(":")
        require(sep == ":", f"invalid frontmatter line: {line}")
        data[key.strip()] = val.strip().strip('"').strip("'")
    return data


def parse_openai_yaml(text):
    sections = {}
    current = None
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        key, sep, val = line.strip().partition(":")
        require(sep == ":", f"invalid openai.yaml line: {line}")
        val = val.strip().strip('"').strip("'")
        if indent == 0:
            current = key
            sections[current] = {} if not val else val
        else:
            require(isinstance(sections.get(current), dict), f"unexpected nested key: {line}")
            sections[current][key] = val
    return sections


def validate(profile):
    require(isinstance(profile, dict), "profile must be an object")
    require(need(profile, "kind", "missing kind") in {"product", "component", "movement"}, "unknown kind")
    require(
        need(profile, "title", "missing title")
        and need(profile, "sources", "missing sources")
        and need(profile, "findings", "missing findings"),
        "empty profile",
    )
    sources, origins = {}, {}
    for source in profile["sources"]:
        key = need(source, "id", "missing source id")
        require(isinstance(key, str) and key and key not in origins, "duplicate source")
        date.fromisoformat(need(source, "date", "missing source date"))
        for k in ("location", "state", "method", "element", "evidence"):
            require(need(source, k, f"missing source {k}"), "source details")
        require("viewport" in source, "missing viewport")
        require(source["method"] in VALID_METHODS, f"unknown method: {source['method']}")
        sources[key] = source
        origins[key] = {key}
    for finding in profile["findings"]:
        key = need(finding, "id", "missing finding id")
        label = need(finding, "label", "missing finding label")
        refs = need(finding, "supports", "missing finding supports")
        prop = need(finding, "property", "missing finding property")
        rationale = need(finding, "rationale", "missing rationale")
        value = need(finding, "value", "missing finding value")
        require(isinstance(key, str) and key and key not in origins and prop, "ambiguous finding")
        require(label in {"measured", "observed", "inferred", "recommended", "unknown"}, "bad label")
        require(rationale, "missing rationale")
        require(
            isinstance(refs, list) and refs and all(isinstance(r, str) and r in origins for r in refs),
            "untraceable evidence",
        )
        require((label == "unknown") == (value is None), "unknown must be null")
        if label != "unknown":
            require(has_value(value), "empty value for non-unknown finding")
        # An unknown can document a gap, but cannot carry evidence forward.
        origins[key] = set() if label == "unknown" else set().union(*(origins[r] for r in refs))
        if label != "unknown":
            require(origins[key], "no supporting evidence beyond unknowns")
        if label == "observed" and CSS_VALUE.search(json.dumps(value)):
            methods = {sources[r]["method"] for r in origins[key]}
            require(
                methods & {"source", "documentation", "computed-style", "geometry"},
                "exact CSS needs declared or rendered evidence",
            )
        if label == "measured":
            require(
                all(
                    r in sources
                    and sources[r]["method"] in {"computed-style", "geometry"}
                    and sources[r]["viewport"]
                    for r in refs
                ),
                "measurement needs rendered evidence",
            )


class Package(unittest.TestCase):
    def test_portable_files(self):
        expected_implicit = {
            "human-design": "false",
            "human-design-fundamentals": "true",
        }
        for name in ("human-design", "human-design-fundamentals"):
            folder = ROOT / name
            skill_file = folder / "SKILL.md"
            yaml_file = folder / "agents/openai.yaml"
            self.assertTrue(skill_file.is_file(), name)
            self.assertTrue(yaml_file.is_file(), name)

            fm = parse_skill_frontmatter(skill_file.read_text())
            self.assertEqual(fm.get("name"), name, f"{skill_file} name mismatch")
            self.assertTrue(fm.get("description"), f"{skill_file} missing description")

            meta = parse_openai_yaml(yaml_file.read_text())
            iface = meta.get("interface", {})
            self.assertTrue(iface.get("display_name"), f"{yaml_file} missing display_name")
            self.assertTrue(iface.get("short_description"), f"{yaml_file} missing short_description")
            policy = meta.get("policy", {})
            self.assertEqual(
                policy.get("allow_implicit_invocation"),
                expected_implicit[name],
                f"{yaml_file} allow_implicit_invocation mismatch",
            )

            for page in folder.rglob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                    if link.startswith(("http://", "https://", "#")):
                        continue
                    target = link.split("#", 1)[0]
                    path = (page.parent / target).resolve()
                    self.assertIn(ROOT.resolve(), path.parents, link)
                    self.assertTrue(path.is_file(), f"{page} -> {link}")

    @unittest.skipIf(CUSTOM_ROOT, "repo-only check skipped for custom skills root")
    def test_repo_links(self):
        pages = [REPO_ROOT / "README.md"]
        for sub in ("tests", "docs"):
            subdir = REPO_ROOT / sub
            if subdir.is_dir():
                pages.extend(sorted(subdir.rglob("*.md")))
        for page in pages:
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text()):
                if link.startswith(("http://", "https://", "#")):
                    continue
                target = link.split("#", 1)[0]
                path = (page.parent / target).resolve()
                self.assertIn(REPO_ROOT.resolve(), path.parents, link)
                self.assertTrue(path.is_file(), f"{page} -> {link}")

    @unittest.skipIf(CUSTOM_ROOT, "repo-only check skipped for custom skills root")
    def test_zip_parity(self):
        archive = REPO_ROOT / "Human-Design.zip"
        if not archive.is_file():
            self.skipTest("Human-Design.zip not present")
        with zipfile.ZipFile(archive) as zf:
            names = set(zf.namelist())
            for skill_file in sorted((REPO_ROOT / "skills").rglob("*")):
                if skill_file.is_file():
                    rel = skill_file.relative_to(REPO_ROOT).as_posix()
                    self.assertIn(rel, names, f"missing from zip: {rel}")
            for name in sorted(names):
                disk = REPO_ROOT / name
                self.assertTrue(disk.is_file(), f"zip entry missing on disk: {name}")
                self.assertEqual(zf.read(name), disk.read_bytes(), f"zip mismatch: {name}")


class Profiles(unittest.TestCase):
    def test_screenshot_cannot_prove_css(self):
        data = json.loads((DIRECTOR / "assets/profile.json").read_text())
        datum = data["findings"][0]
        for value in (
            "24px",
            "1.5rem",
            {"size": "24px"},
            "#efefef",
            "oklab(0.7 0.1 -0.1)",
            "color-mix(in srgb, red, blue)",
        ):
            datum.update(label="observed", value=value)
            with self.assertRaisesRegex(ValueError, "CSS"):
                validate(data)
        datum.update(label="recommended", value="24px", supports=["crop"])
        validate(data)
        datum.update(label="observed")
        data["sources"][0]["method"] = "source"
        validate(data)

    def test_unknown_cannot_justify_recommendation(self):
        data = json.loads((DIRECTOR / "assets/profile.json").read_text())
        unknown, observation, suggestion = data["findings"]
        suggestion.update(supports=[unknown["id"]])
        with self.assertRaisesRegex(ValueError, "evidence"):
            validate(data)
        observation.update(label="inferred", supports=[unknown["id"]])
        suggestion.update(supports=[observation["id"]])
        with self.assertRaisesRegex(ValueError, "evidence"):
            validate(data)
        observation.update(supports=["crop"])
        suggestion.update(supports=[unknown["id"], observation["id"]])
        validate(data)

    def test_library(self):
        for kind in ("product", "component", "movement"):
            with self.subTest(kind=kind):
                path = PROFILES / (kind + ".json")
                self.assertTrue(path.is_file(), str(path))
                data = json.loads(path.read_text())
                self.assertEqual(data["kind"], kind)
                validate(data)
                self.assertIn("recommended", {f["label"] for f in data["findings"]})

    def test_evidence(self):
        path = DIRECTOR / "assets" / "profile.json"
        self.assertTrue(path.is_file(), str(path))
        data = json.loads(path.read_text())
        validate(data)
        datum = data["findings"][0]
        datum.update(label="measured", value="24px")
        with self.assertRaisesRegex(ValueError, "rendered evidence"):
            validate(data)
        data["sources"][0].update(method="computed-style", viewport="1280x720 CSS px")
        validate(data)
        for refs in ([], ["absent"]):
            datum.update(label="recommended", supports=refs)
            with self.assertRaisesRegex(ValueError, "untraceable"):
                validate(data)

    def test_strict_validation_edges(self):
        base = json.loads((DIRECTOR / "assets" / "profile.json").read_text())

        # Empty string rejected for measured / observed
        empty_measured = copy.deepcopy(base)
        empty_measured["sources"][0].update(method="computed-style", viewport="1280x720 CSS px")
        empty_measured["findings"][0].update(label="measured", value="")
        with self.assertRaisesRegex(ValueError, "empty value"):
            validate(empty_measured)

        empty_observed = copy.deepcopy(base)
        empty_observed["findings"][1].update(value="   ")
        with self.assertRaisesRegex(ValueError, "empty value"):
            validate(empty_observed)

        # Unrecognized method rejected
        bad_method = copy.deepcopy(base)
        bad_method["sources"][0]["method"] = "guesswork"
        with self.assertRaisesRegex(ValueError, "unknown method"):
            validate(bad_method)

        # Missing required key raises ValueError (not KeyError)
        missing_key = copy.deepcopy(base)
        del missing_key["sources"][0]["date"]
        with self.assertRaisesRegex(ValueError, "missing source date"):
            validate(missing_key)

        # 'unavailable' allowed for blocked sources, cannot prove CSS or measured values
        blocked = copy.deepcopy(base)
        blocked["sources"][0]["method"] = "unavailable"
        blocked["findings"] = [blocked["findings"][0]]
        validate(blocked)
        blocked["findings"][0].update(label="observed", value="24px")
        with self.assertRaisesRegex(ValueError, "CSS"):
            validate(blocked)
        blocked["findings"][0].update(label="measured", value="24px")
        with self.assertRaisesRegex(ValueError, "rendered evidence"):
            validate(blocked)

    def test_methods_documented_in_research(self):
        research = (DIRECTOR / "references" / "research.md").read_text()
        for method in sorted(VALID_METHODS):
            self.assertIn(f"`{method}`", research, f"method missing from research.md: {method}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
