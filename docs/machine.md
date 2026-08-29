# This machine

Every `> [!machine] On your computer` callout must be true of the machine the
reader is sitting at. **Nothing in this file may be guessed.** Each line below
was read off the running system with `hyprctl binds` and `command -v`, not
recalled.

If you are writing or revising a lesson: do not invent a keystroke. If the
keystroke you need is not on this page, say so and leave it out rather than
guessing. A wrong first keystroke teaches a child that the instructions lie.

## The machine

Omarchy: Arch Linux running the **Hyprland** window manager.

Windows **tile** — they arrange themselves side by side and do not overlap.
There are no title bars, no minimise/maximise/close buttons, no desktop icons,
and no taskbar. There is a thin bar across the top of the screen. Almost
everything is done with the keyboard.

`SUPER` is the key with a logo on it, on the bottom row, just left of the space
bar. It is a modifier: pressing it **on its own does nothing**. It is always
held down while another key is pressed.

## Verified keybindings

| Keys | What happens |
|------|--------------|
| `SUPER` + `Return` | Opens a terminal |
| `SUPER` + `Space` | Opens the Omarchy menu |
| `SUPER` + `Alt` + `Space` | Opens the apps menu — type a program's name here |
| `SUPER` + `Shift` + `F` | Opens the file manager |
| `SUPER` + `Shift` + `B` | Opens the web browser |
| `SUPER` + `W` | Closes the window you are in |
| `SUPER` + `Shift` + `Q` | Forces a stuck window to close |
| `SUPER` + `←` `→` `↑` `↓` | Moves to the window in that direction |
| `SUPER` + hold left mouse button and drag | Moves a window |
| `SUPER` + hold right mouse button and drag | Resizes a window |
| `SUPER` + `F` | Makes the window fill the screen |
| `SUPER` + `1` … `0` | Switches to workspace 1 … 10 |
| `SUPER` + `Shift` + `1` … `0` | Moves this window to that workspace |
| `SUPER` + `Tab` | Next workspace |
| `SUPER` + `Escape` | System menu (log out, restart, shut down) |
| `Ctrl` + `Alt` + `Delete` | Closes every window |

### Not bound — do not tell him to press these

- `SUPER` on its own. It is a modifier and opens nothing.
- `SUPER` + `T`. The terminal is `SUPER` + `Return`.
- `SUPER` + `E`, `SUPER` + `B`, `SUPER` + `A`, `SUPER` + `C`.

## Verified programs

Only name a program that is actually installed:

| Program | Type this in the apps menu | What it is |
|---------|---------------------------|------------|
| `nautilus` | `Files` | The file manager |
| `foot` | `foot` | The terminal |
| `chromium` | `Chromium` | The web browser |
| `omawrite` | `Omawrite` | A simple text editor |
| `libreoffice` | `LibreOffice Writer` | A word processor |

### Not installed — never name these

`gedit`, `firefox`, `kitty`, `thunar`, `dolphin`, `nemo`, Notepad, Finder.

## Two ways to open the file manager

Both are true; prefer the first, because it is one step and cannot be mistyped:

1. `SUPER` + `Shift` + `F`.
2. `SUPER` + `Alt` + `Space`, type `Files`, press `Enter`.

## Terminal copy and paste

The terminal does not use `Ctrl+C` for copy — there, `Ctrl+C` stops whatever is
running. Copy is `Ctrl` + `Shift` + `C` and paste is `Ctrl` + `Shift` + `V`.
This catches adults out too, and it is worth saying plainly wherever it comes
up.
