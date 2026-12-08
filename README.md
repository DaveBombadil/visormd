# visormd

**English** · [Español](README.es.md) · [Website](https://davebombadil.github.io/visormd/) · [Releases](https://github.com/DaveBombadil/visormd/releases)

A minimalist Markdown viewer for Linux. It opens a window that contains only the
rendered document: no buttons, no menu, no status bar, no scrollbar. Keyboard
only.

![visormd showing a document](assets/screenshot.png)

## Features

- GitHub Flavored Markdown: headings, tables, task lists, footnotes, code,
  strikethrough, autolinks and raw HTML (with dangerous tags filtered out).
- Images and relative links resolved against the opened file.
- Real whole-document zoom (`+`/`-`), reading or full width (`w`), and
  fit-to-height (`h`).
- Instant dark mode with `i`.
- A single Python script: no frameworks, no build step, no npm dependencies.

## Requirements

Linux with:

- Python 3
- GTK 3 and PyGObject
- WebKit2GTK 4.1
- [`cmark-gfm`](https://github.com/github/cmark-gfm)

Tested on Omarchy/Arch with Hyprland and Wayland. On other distributions,
install the equivalent Gtk 3, WebKit2GTK 4.1, PyGObject and `cmark-gfm`
packages; package names vary.

## Installation

Install the runtime dependencies first (Arch/Omarchy):

```sh
sudo pacman -S python-gobject webkit2gtk-4.1 cmark-gfm
```

Then clone and install:

```sh
git clone https://github.com/DaveBombadil/visormd.git
cd visormd
make install          # copies the executable to ~/.local/bin
```

`~/.local/bin` must be in your `PATH`. For development, use a symlink and edit
the script directly:

```sh
ln -sf "$PWD/visormd" "$HOME/.local/bin/visormd"
```

Uninstall:

```sh
make uninstall
```

## Usage

```sh
visormd document.md
visormd -d document.md        # start in dark mode
visormd -                     # read Markdown from stdin
cat document.md | visormd
visormd document.md &         # do not block the terminal
visormd directory/            # opens README.md if present
visormd examples/demo.md      # try the bundled demo
```

The process occupies the terminal until you close the window. External links
open in your browser; internal links (`#section`) jump to the heading.

## Keys

| Key | Action |
| --- | --- |
| `↑` / `↓` | scroll three lines |
| `PgUp` / `PgDn` | scroll one page |
| `Space` / `Shift+Space` | page down / page up |
| `Home` / `End` | top / bottom |
| `i` / `I` | invert colors (light ↔ dark) |
| `+` / `=` or numpad `+` | zoom in the whole document |
| `-` / `_` or numpad `-` | zoom out |
| `w` / `W` | reading width ↔ full window width |
| `h` / `H` | shrink the document to fit the window height |
| `0` or numpad `0` | reset zoom and width |
| `q` / `Esc` | close |

Zoom scales the whole document, not just text. `h` only reduces the zoom (the
document shrinks to fit the window; long documents can become very small), and
`0` returns to the normal size.

Keys act on the focused window. If a key does not respond, click the document or
focus the window again; the viewer restores keyboard focus automatically.

Mouse wheel and touch scrolling also work. There is no scrollbar: the document is
all you see.

## How it works

`cmark-gfm` converts Markdown to HTML and WebKit2GTK renders it inside a GTK
window. Typography, margins and colors are defined in CSS; navigation and
commands are implemented in JavaScript inside the page, with a minimal bridge to
GTK for zoom and quitting.

It creates no configuration and stores no state: zoom, width, position and dark
mode live only for the session.

## Limitations

- Depends on `cmark-gfm`; it does not bundle its own parser.
- No search, outline or editing: it is a viewer only.
- `h` does not enlarge documents that already fit vertically; it only shrinks.
- Keys require the window to be focused.

## License

MIT. See [LICENSE](LICENSE).

## Contributing

Issues and pull requests are welcome. Keep the spirit of the project: one window,
one document, the keyboard and little else. Include a screenshot or a clear
description if the change affects the interface.
