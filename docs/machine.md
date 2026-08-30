# This machine

Every `> [!machine] On your computer` callout must be true of the machine the
reader is sitting at. **Nothing in this file may be guessed.**

These facts were read off **`bumblebee`**, logged in as **`elliot`** — the
machine the reader actually uses — with `tools/machine-facts.sh` on
2026-08-30. Re-run it after any change to that machine:

```bash
ssh elliot@bumblebee 'bash -s' < tools/machine-facts.sh
```

If a keystroke you need is not on this page, leave it out rather than guessing.
A wrong first keystroke teaches a child that the instructions lie.

## The machine

Omarchy 4.0.0.alpha: Arch Linux running the **Hyprland** window manager.

A Dell OptiPlex 9020 — a **desktop tower**, no battery. A lesson may say "the
tower" and "the power button on the front".

Windows **tile**: they arrange themselves side by side and do not overlap.
There are no title bars, no minimise/maximise/close buttons, no desktop icons,
and no taskbar. There is a thin bar across the top of the screen. Almost
everything is done with the keyboard.

`SUPER` is the key with a logo on it, on the bottom row, just left of the space
bar. It is a modifier: pressing it **on its own does nothing**.

The login shell is **bash**. The prompt shows `elliot@bumblebee`, and the home
folder is `/home/elliot`. Never write `kyle` or another username into a lesson.

## Verified keybindings

| Keys | What happens |
|------|--------------|
| `SUPER` + `Return` | Opens a terminal |
| `SUPER` + `Space` | Opens the Omarchy menu |
| `SUPER` + `Alt` + `Space` | Opens the apps menu — type a program's name here |
| `SUPER` + `Shift` + `F` | Opens the file manager |
| `SUPER` + `Shift` + `B` | Opens the web browser |
| `SUPER` + `W` | Closes the window you are in |
| `SUPER` + `←` `→` `↑` `↓` | Moves to the window in that direction |
| `SUPER` + hold left mouse button and drag | Moves a window |
| `SUPER` + hold right mouse button and drag | Resizes a window |
| `SUPER` + `F` | Makes the window fill the screen |
| `SUPER` + `1` … `0` | Switches to workspace 1 … 10 |
| `SUPER` + `Shift` + `1` … `0` | Moves this window to that workspace |
| `SUPER` + `Escape` | System menu (log out, restart, shut down) |
| `Ctrl` + `Alt` + `Delete` | Closes every window |

### Not bound — do not tell him to press these

- `SUPER` on its own. It is a modifier and opens nothing.
- `SUPER` + `T`. The terminal is `SUPER` + `Return`.
- `SUPER` + `Shift` + `Q`. There is **no** force-close binding on this machine.
- `SUPER` + `E`, `SUPER` + `B`, `SUPER` + `A`, `SUPER` + `C`.

## Verified programs

| Program | Type this in the apps menu | What it is |
|---------|---------------------------|------------|
| `nautilus` | `Files` | The file manager |
| `foot` | `foot` | The terminal |
| `chromium` | `Chromium` | The web browser |
| `omawrite` | `Omawrite` | A simple text editor |
| `libreoffice` | `LibreOffice Writer` | A word processor |

### Not installed — never name these

`gedit`, `firefox`, `kitty`, `ghostty`, `alacritty`, `thunar`, `dolphin`,
`nemo`, Notepad, Finder.

## Things that are true everywhere, and here

Not window-manager keybindings, so not in the table above, but verified here
and lessons **should** teach them:

| Fact | Verified how |
|------|--------------|
| `Ctrl` + `C` copies and `Ctrl` + `V` pastes in ordinary programs | Standard in every GTK and Qt program here |
| `Ctrl` + `A` selects everything | Same |
| `Ctrl` + `Z` undoes the last thing | Same |
| `Ctrl` + `S` saves | Same |
| `Esc` closes a menu or a box without choosing anything | Same |
| `F2` renames the selected file in the file manager | Nautilus is installed |
| The `Delete` key sends the selected file to Trash | Nautilus is installed |
| `Tab` completes a half-typed command or filename | The shell is bash, which completes on `Tab` |
| Pressing `Tab` twice lists every name that matches | Same |
| `ls`, `pwd`, `cd`, `mkdir`, `cat`, `cp`, `mv`, `rm` | All present; `cd` is a shell builtin |

Do not delete a step merely because it is absent from the keybinding table.
That table covers **window-manager** shortcuts.

## The home folder

There is **no Desktop folder**: `XDG_DESKTOP_DIR` points at the home folder
itself, so the file manager sidebar does not list one. The sidebar shows Home,
Documents, Downloads, Music, Pictures, Videos and Trash.

`/home/elliot` already contains: `Documents`, `Downloads`, `Games`, `Music`,
`Pictures`, `Projects`, `Videos`, `Work`. **`Downloads` is empty** and
**`Games` is already set up** — see below.

## The games are already installed

The reader does not have to download these. `~/Games` holds:

| Folder | What | Runs with | Works? |
|--------|------|-----------|--------|
| `~/Games/keen/keen1` | Commander Keen 1, shareware | `keen` | **yes**, via DOSBox |
| `~/Games/wolf3d` | Wolfenstein 3D shareware, episode 1 | `wolf3d` | **no** — needs `ecwolf` |
| `~/Games/duke3d` | Duke Nukem 3D shareware | `duke3d` | eduke32 is installed |

`dosbox` is installed (dosbox-staging 0.83.0). Typing `keen` with no arguments
runs the only episode present. `~/Games/README.md` on that machine documents
the layout, including how to add more episodes.

`ecwolf` is **not** installed, so `wolf3d` exits with
`ecwolf not installed. Run: yay -S ecwolf`. Until then the Wolfenstein lesson
cannot be finished.

## Not installed, and needed

| Missing | Blocks | Fix, on bumblebee |
|---------|--------|-------------------|
| `arduino-ide` | all 5 Arduino lessons | `sudo pacman -S arduino-ide` |
| `ecwolf` | Running Wolfenstein 3D | `yay -S ecwolf` |

There is no `~/Arduino` sketchbook folder, because the IDE has never run.

## Pybricks, for the hub

LEGO publish no Linux SPIKE application, so the Spike lessons use **Pybricks**.
Verified against pybricks.com:

- It is a **website**, `code.pybricks.com`. Nothing is installed on the computer.
- It needs **Chrome, Edge or Chromium**, because it talks to the hub through
  Web Bluetooth. Chromium is installed here.
- Linux is supported. The SPIKE Prime hub is supported, as the **Prime Hub**.
- Installing Pybricks **replaces the LEGO firmware**, reversibly, from the same
  site: tools menu, *Restore official LEGO firmware*.
- The first install needs a **microUSB cable**. After that, Bluetooth.
- The language is **MicroPython**.

Bluetooth on bumblebee: controller `00:15:83:E9:B4:56` present,
`bluetooth.service` active.

## Terminal copy and paste

The terminal does not use `Ctrl+C` for copy — there, `Ctrl+C` stops whatever is
running. Copy is `Ctrl` + `Shift` + `C` and paste is `Ctrl` + `Shift` + `V`.
This catches adults out too, and is worth saying plainly wherever it comes up.
