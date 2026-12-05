import json
from pathlib import Path
import tempfile
import unittest

from tools.studio import timeline


class TimelineTests(unittest.TestCase):
    def test_example_and_bad_edits(self):
        example = Path(__file__).resolve().parents[1] / "examples" / "launch.json"
        self.assertEqual(timeline(example)[2], 288)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.json"
            for section, index, key, bad in (
                ("shots", 1, "start", 71),
                ("shots", 0, "end", True),
                ("shots", 1, "id", "hook"),
                ("cues", 0, "frame", 288),
            ):
                with self.subTest(section=section, key=key):
                    draft = json.loads(example.read_text(encoding="utf-8"))
                    draft[section][index][key] = bad
                    path.write_text(json.dumps(draft), encoding="utf-8")
                    with self.assertRaises(ValueError):
                        timeline(path)


if __name__ == "__main__":
    unittest.main()
