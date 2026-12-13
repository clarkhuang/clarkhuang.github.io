import tempfile
import unittest
from pathlib import Path
from compose_pages import share_book_media


class PublishedMedia(unittest.TestCase):
    def test_preview_shares_only_equal_book_files(self):
        with tempfile.TemporaryDirectory() as root:
            live = Path(root)
            preview = live / "staging"
            for directory in (live, preview):
                (directory / "videos").mkdir(parents=True)
                (directory / "videos/book-a.mp4").write_bytes(b"same")
                (directory / "videos/se501-01.mp4").write_bytes(b"same")
                (directory / "videos/book-b.mp4").write_bytes(b"AB" if directory == live else b"CD")
            (preview / "videos/book-new.mp4").write_bytes(b"new")
            page = preview / "index.html"
            page.write_text("/staging/videos/book-a.mp4#t=25 /staging/videos/book-b.mp4")
            share_book_media(live)
            self.assertEqual(page.read_text(), "/videos/book-a.mp4#t=25 /staging/videos/book-b.mp4")
            self.assertFalse((preview / "videos/book-a.mp4").exists())
            self.assertEqual((live / "videos/book-a.mp4").read_bytes(), b"same")
            self.assertEqual((preview / "videos/book-b.mp4").read_bytes(), b"CD")
            self.assertTrue((preview / "videos/book-new.mp4").exists())
            self.assertTrue((preview / "videos/se501-01.mp4").exists())
