import tempfile
import unittest
from pathlib import Path
from check import ROOT, review


class Review(unittest.TestCase):
    def test_example(self):
        self.assertEqual(review(), (2, 3, 2))

    def test_inconsistent_records(self):
        examples = [('roadmap', '30,R01', '30,R99'), ('roadmap', '60,R02', '60,R01'),
                    ('roadmap', '90,R01', '91,R01'), ('risks', 'R02,', 'R01,'),
                    ('metrics', 'IT lead', ' ')]
        for name, old, new in examples:
            with self.subTest(old=old), tempfile.TemporaryDirectory() as tmp:
                for path in ROOT.glob('*.csv'):
                    data = path.read_text()
                    if path.stem == name:
                        data = data.replace(old, new)
                    (Path(tmp) / path.name).write_text(data)
                with self.assertRaises(ValueError):
                    review(Path(tmp))
