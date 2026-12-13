import unittest
from artifact_replay_lock import run

class DecemberRegression(unittest.TestCase):
    def test_equivalent_manifest_paths_are_rejected(self):
        import tempfile
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaisesRegex(ValueError,'Duplicate path'):
                run({'root':root,'files':[{'path':'dir/file.txt'},{'path':'dir/./file.txt'}]})
