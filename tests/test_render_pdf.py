"""Exercise the delivery renderer with synthetic letterhead content."""

import unittest
from unittest.mock import Mock

from scripts import render_pdf


class LetterheadTests(unittest.TestCase):
    def test_no_cover_uses_company_contact_only(self):
        canvas = Mock()
        cfg = {"watermark": "", "meta": [], "logo": None, "footer": "", "doc_id": "DEMO"}
        draw = render_pdf.page_drawer(cfg, render_pdf.palette(), first_page=True, cover_first=False)
        draw(canvas, Mock(pagesize=render_pdf.LETTER, page=1))
        labels = [call.args[2] for call in canvas.drawString.call_args_list]
        self.assertFalse(any("@" in label for label in labels))
        self.assertIn("complete.tech", labels)
