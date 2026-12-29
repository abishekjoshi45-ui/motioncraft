import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('installer', ROOT / 'scripts/install.py')
installer = importlib.util.module_from_spec(spec); spec.loader.exec_module(installer)

class InstallerTests(unittest.TestCase):
    def test_copy_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            dst = Path(d) / 'skills'
            paths = installer.install(ROOT/'skills', dst, [])
            self.assertEqual(len(paths), 3)
            self.assertTrue(all((p/'SKILL.md').is_file() for p in paths))
            with self.assertRaises(FileExistsError): installer.install(ROOT/'skills', dst, [])
    def test_unknown_skill(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError): installer.install(ROOT/'skills', Path(d), ['missing'])
