"""Check the portable skills directory, optionally supplied as argv[1]."""
import json
import re
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(sys.argv.pop(1)) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "skills"
DIRECTOR = ROOT / "human-design"
PROFILES = DIRECTOR / "references" / "profiles"
CSS_VALUE = re.compile(
    r"\d(?:px|r?em|r?lh|pt|p[ci]|mm|cm|in|[sld]?v[hw]|ch|ex|fr|ms|s)\b"
    r"|\d%|#[\da-f]{3,8}\b|(?:rgba?|hsla?|oklch|var)\(",
    re.IGNORECASE,
)


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def validate(profile):
    require(profile["kind"] in {"product", "component", "movement"}, "unknown kind")
    require(profile["title"] and profile["sources"] and profile["findings"], "empty profile")
    sources, origins = {}, {}
    for source in profile["sources"]:
        key = source["id"]
        require(key and key not in origins, "duplicate source")
        date.fromisoformat(source["date"])
        require(all(source[k] for k in ("location", "state", "method", "element", "evidence")), "source details")
        require("viewport" in source, "missing viewport")
        sources[key] = source
        origins[key] = {key}
    for finding in profile["findings"]:
        key, label, refs = finding["id"], finding["label"], finding["supports"]
        require(key and key not in origins and finding["property"], "ambiguous finding")
        require(label in {"measured", "observed", "inferred", "recommended", "unknown"}, "bad label")
        require(finding["rationale"], "missing rationale")
        require(isinstance(refs, list) and refs and all(r in origins for r in refs), "untraceable evidence")
        require((label == "unknown") == (finding["value"] is None), "unknown must be null")
        # An unknown can document a gap, but cannot carry evidence forward.
        origins[key] = set() if label == "unknown" else set().union(*(origins[r] for r in refs))
        if label != "unknown":
            require(origins[key], "no supporting evidence beyond unknowns")
        if label == "observed" and CSS_VALUE.search(json.dumps(finding["value"])):
            methods = {sources[r]["method"] for r in origins[key]}
            require(methods & {"source", "documentation", "computed-style", "geometry"},
                    "exact CSS needs declared or rendered evidence")
        if label == "measured":
            require(all(r in sources and sources[r]["method"] in {"computed-style", "geometry"}
                        and sources[r]["viewport"] for r in refs), "measurement needs rendered evidence")


class Package(unittest.TestCase):
    def test_portable_files(self):
        for name in ("human-design", "human-design-fundamentals"):
            folder = ROOT / name
            self.assertTrue((folder / "SKILL.md").is_file(), name)
            self.assertTrue((folder / "agents/openai.yaml").is_file(), name)
            for page in folder.rglob("*.md"):
                for link in re.findall(r'\]\(([^)]+)\)', page.read_text()):
                    if link.startswith("https://"):
                        continue
                    path = (page.parent / link).resolve()
                    self.assertIn(ROOT.resolve(), path.parents, link)
                    self.assertTrue(path.is_file(), f"{page} -> {link}")


class Profiles(unittest.TestCase):
    def test_screenshot_cannot_prove_css(self):
        data = json.loads((DIRECTOR / "assets/profile.json").read_text())
        datum = data["findings"][0]
        for value in ("24px", "1.5rem", {"size": "24px"}, "#efefef"):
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


if __name__ == "__main__":
    unittest.main(verbosity=2)
