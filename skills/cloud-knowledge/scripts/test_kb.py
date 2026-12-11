import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('kb', Path(__file__).with_name('kb.py'))
kb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kb)


class KnowledgeBaseTests(unittest.TestCase):
    def test_rebuild_preserves_notes_and_builds_vault_relative_canvas(self):
        with tempfile.TemporaryDirectory() as folder:
            vault = Path(folder)
            (vault / '.obsidian').mkdir()
            root = vault / '知识库'
            (root / 'topics').mkdir(parents=True)
            (root / 'assets').mkdir()
            (root / '使用说明.md').write_text('# Guide')
            (root / 'assets' / 'test.svg').write_text('<svg/>')
            meta = dict(title='Test', summary='Example', category='Networking', updated='2026-12-11', verified='2026-12-10', aliases=['DNS'], tags=['cloud'], related=[], sources=['https://example.com/docs'])
            note = root / 'topics' / 'test.md'
            original = '---\n' + '\n'.join(f'{k}: {json.dumps(v)}' for k, v in meta.items()) + '\n---\n# Test\n![Flow](../assets/test.svg)\nPersonal annotation stays.\n'
            note.write_text(original)
            kb.rebuild(root)
            first_home = (root / '首页.md').read_text()
            kb.rebuild(root)
            self.assertEqual(note.read_text(), original)
            self.assertEqual((root / '首页.md').read_text(), first_home)
            self.assertEqual(kb.check(root), 1)
            canvas = json.loads((root / '知识地图.canvas').read_text())
            self.assertEqual(next(n['file'] for n in canvas['nodes'] if n['type'] == 'file'), '知识库/topics/test.md')
            first_meta = dict(meta, title='Start here', order=1)
            first_note = root / 'topics' / 'zzz-foundation.md'
            first_note.write_text('---\n' + '\n'.join(f'{k}: {json.dumps(v)}' for k, v in first_meta.items()) + '\n---\n![Flow](../assets/test.svg)\n')
            kb.rebuild(root)
            home = (root / '首页.md').read_text()
            self.assertLess(home.index('[Start here]'), home.index('[Test]'))
            self.assertEqual(kb.check(root), 2)
            (root / 'assets' / 'test.svg').unlink()
            with self.assertRaisesRegex(ValueError, 'missing or out-of-library link'):
                kb.check(root)

    def test_handwritten_index_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'topics').mkdir()
            (root / '首页.md').write_text('My handwritten home')
            with self.assertRaisesRegex(ValueError, 'handwritten'):
                kb.rebuild(root)
            self.assertEqual((root / '首页.md').read_text(), 'My handwritten home')


if __name__ == '__main__':
    unittest.main()
