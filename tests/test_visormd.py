"""Unit tests for visormd's pure seams."""

from __future__ import annotations

import importlib.machinery
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
loader = importlib.machinery.SourceFileLoader(
    "visormd_under_test", str(ROOT / "visormd")
)
spec = importlib.util.spec_from_loader(loader.name, loader)
visormd = importlib.util.module_from_spec(spec)
sys.modules[loader.name] = visormd
loader.exec_module(visormd)


class DecodeMessageTests(unittest.TestCase):
    def test_zoom_directions(self) -> None:
        self.assertEqual(
            visormd.decode_message('{"action":"zoom","direction":"in"}'),
            visormd.Zoom("in"),
        )
        self.assertEqual(
            visormd.decode_message('{"action":"zoom","direction":"out"}'),
            visormd.Zoom("out"),
        )
        self.assertEqual(
            visormd.decode_message('{"action":"zoom","direction":"reset"}'),
            visormd.Zoom("reset"),
        )

    def test_zoom_rejects_unknown_direction(self) -> None:
        self.assertIsNone(
            visormd.decode_message('{"action":"zoom","direction":"sideways"}')
        )

    def test_fit_height(self) -> None:
        self.assertEqual(
            visormd.decode_message('{"action":"fit-height"}'),
            visormd.FitHeight(),
        )

    def test_theme_requires_boolean(self) -> None:
        self.assertEqual(
            visormd.decode_message('{"action":"theme","dark":true}'),
            visormd.Theme(True),
        )
        self.assertEqual(
            visormd.decode_message('{"action":"theme","dark":false}'),
            visormd.Theme(False),
        )
        self.assertIsNone(visormd.decode_message('{"action":"theme","dark":1}'))

    def test_open_requires_string(self) -> None:
        self.assertEqual(
            visormd.decode_message('{"action":"open","url":"file:///x.md"}'),
            visormd.Open("file:///x.md"),
        )
        self.assertIsNone(visormd.decode_message('{"action":"open","url":1}'))

    def test_invalid_messages(self) -> None:
        for raw in ("", "not json", "[]", '{"action":"unknown"}'):
            with self.subTest(raw=raw):
                self.assertIsNone(visormd.decode_message(raw))


class KeyMappingTests(unittest.TestCase):
    def test_special_and_printable_keys(self) -> None:
        cases = {
            "KEY_Up": "ArrowUp",
            "KEY_Down": "ArrowDown",
            "KEY_Page_Up": "PageUp",
            "KEY_Page_Down": "PageDown",
            "KEY_Home": "Home",
            "KEY_End": "End",
            "KEY_i": "i",
            "KEY_I": "I",
            "KEY_plus": "+",
            "KEY_equal": "=",
            "KEY_minus": "-",
            "KEY_underscore": "_",
            "KEY_0": "0",
            "KEY_KP_0": "0",
            "KEY_KP_Add": "+",
            "KEY_KP_Subtract": "-",
            "KEY_space": " ",
            "KEY_w": "w",
            "KEY_h": "h",
        }
        for name, expected in cases.items():
            with self.subTest(name=name):
                keyval = getattr(visormd.Gdk, name)
                self.assertEqual(visormd.command_for_key(keyval), expected)

    def test_non_commands(self) -> None:
        for name in ("KEY_Tab", "KEY_Return", "KEY_Escape"):
            with self.subTest(name=name):
                keyval = getattr(visormd.Gdk, name)
                self.assertIsNone(visormd.command_for_key(keyval))


class UriAndSourceTests(unittest.TestCase):
    def test_uri_seam(self) -> None:
        for uri in (
            "http://example.com",
            "https://example.com",
            "mailto:a@b.c",
            "file:///tmp/x.md",
        ):
            with self.subTest(uri=uri):
                self.assertTrue(visormd.is_openable_uri(uri))
        for uri in ("javascript:alert(1)", "ftp://example.com", "relative.md"):
            with self.subTest(uri=uri):
                self.assertFalse(visormd.is_openable_uri(uri))

    def test_directory_base_uri_has_trailing_slash(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = visormd.directory_base_uri(Path(directory))
            self.assertTrue(base.startswith("file://"))
            self.assertTrue(base.endswith("/"))

    def test_read_source_returns_named_source(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "doc.md"
            path.write_text("# Hola\n", encoding="utf-8")
            source = visormd.read_source(str(path))
        self.assertEqual(source.text, "# Hola\n")
        self.assertEqual(source.path, path.resolve())
        self.assertEqual(source.title, "doc.md")
        self.assertIsInstance(source, visormd.Source)


class ErrorSeamTests(unittest.TestCase):
    def test_read_source_missing_raises(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.md"
            with self.assertRaises(visormd.VisormdError) as caught:
                visormd.read_source(str(path))
        self.assertIn("file not found", str(caught.exception))

    def test_read_source_directory_without_readme_raises(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(visormd.VisormdError) as caught:
                visormd.read_source(directory)
        self.assertIn("is a directory", str(caught.exception))

    def test_render_markdown_missing_cmark_raises(self) -> None:
        with mock.patch.object(
            visormd.subprocess, "run", side_effect=FileNotFoundError
        ):
            with self.assertRaises(visormd.VisormdError) as caught:
                visormd.render_markdown("# x")
        self.assertIn("cmark-gfm is missing", str(caught.exception))

    def test_render_markdown_failure_raises(self) -> None:
        failed = subprocess.CompletedProcess(
            args=[], returncode=1, stdout="", stderr="boom"
        )
        with mock.patch.object(visormd.subprocess, "run", return_value=failed):
            with self.assertRaises(visormd.VisormdError) as caught:
                visormd.render_markdown("# x")
        self.assertIn("cmark-gfm failed: boom", str(caught.exception))

    def test_main_turns_error_into_message_and_code(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.md"
            stderr = StringIO()
            with redirect_stderr(stderr):
                code = visormd.main([str(path)])
        self.assertEqual(code, 1)
        self.assertTrue(stderr.getvalue().startswith("visormd: "))
        self.assertIn("file not found", stderr.getvalue())


class DecorationTests(unittest.TestCase):
    def test_slugify_matches_github_gfm(self) -> None:
        self.assertEqual(visormd.slugify("A & B"), "a--b")
        self.assertEqual(visormd.slugify("A -- B"), "a----b")
        self.assertEqual(visormd.slugify("C++"), "c")

    def test_decorate_adds_heading_ids_and_wraps_tables(self) -> None:
        rendered = '<h2>A &amp; B</h2><table><tr><td>x</td></tr></table>'
        decorated = visormd.decorate(rendered)
        self.assertIn('<h2 id="a--b">', decorated)
        self.assertIn('<div class="table-wrap"><table>', decorated)
        self.assertIn("</table></div>", decorated)

    def test_wrap_tables_is_a_named_transform(self) -> None:
        self.assertEqual(
            visormd.wrap_tables("<table></table>"),
            '<div class="table-wrap"><table></table></div>',
        )

    def test_duplicate_headings_get_suffixes(self) -> None:
        rendered = visormd.add_heading_ids("<h1>Uno</h1><h2>Uno</h2>")
        self.assertIn('id="uno"', rendered)
        self.assertIn('id="uno-1"', rendered)


class BuildPageTests(unittest.TestCase):
    def test_light_page_has_single_source_background_and_no_lang(self) -> None:
        page = visormd.build_page("<p>x</p>", "doc", False)
        self.assertNotIn("lang=", page)
        self.assertNotIn("__BG_", page)
        self.assertIn(visormd.PAGE_BG_LIGHT, page)
        self.assertIn('class=""', page)

    def test_dark_page_uses_dark_class(self) -> None:
        page = visormd.build_page("<p>x</p>", "doc", True)
        self.assertIn('class="dark"', page)
        self.assertIn(visormd.PAGE_BG_DARK, page)


class PageHasContentTests(unittest.TestCase):
    """The snapshot read-back is what decides whether to reload the page."""

    def surface(self, ink: bool) -> object:
        import cairo

        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, 200, 120)
        ctx = cairo.Context(surface)
        ctx.set_source_rgb(1, 1, 1)
        ctx.paint()
        if ink:
            ctx.set_source_rgb(0, 0, 0)
            ctx.rectangle(10, 10, 120, 20)
            ctx.fill()
        surface.flush()
        return surface

    def test_flat_background_is_not_content(self) -> None:
        self.assertFalse(visormd.page_has_content(self.surface(ink=False)))

    def test_painted_text_is_content(self) -> None:
        self.assertTrue(visormd.page_has_content(self.surface(ink=True)))

    def test_unreadable_surface_is_not_blank(self) -> None:
        self.assertTrue(visormd.page_has_content(object()))


if __name__ == "__main__":
    unittest.main()
