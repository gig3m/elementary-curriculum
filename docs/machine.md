# This machine

> **These facts are from the wrong machine.** They were read off `thanos`
> (user `kyle`), an MSI desktop. The reader works on **`bumblebee`** (user
> `elliot`), which has not been checked yet.
>
> Omarchy's default keybindings should carry across, but the installed
> programs, the username in every path, the chassis and the hardware are all
> unverified there. Some lessons currently print `/home/kyle` and
> `kyle@omarchy`, which will be wrong on his screen.
>
> To fix this, run the gatherer against his machine and update this file from
> what it prints:
>
> ```bash
> ssh elliot@bumblebee 'bash -s' < tools/machine-facts.sh
> ```
>
> Then `tools/lint-lessons.py --binds --software` on that machine to confirm.

Every `> [!machine] On your computer` callout must be true of the machine the
reader is sitting at. **Nothing in this file may be guessed.** Each line below
was read off the running system with `hyprctl binds` and `command -v`, not
recalled.

If you are writing or revising a lesson: do not invent a keystroke. If the
keystroke you need is not on this page, say so and leave it out rather than
guessing. A wrong first keystroke teaches a child that the instructions lie.

## The machine

Omarchy: Arch Linux running the **Hyprland** window manager.

It is a **desktop**, not a laptop: there is a tower with a power button on the
front, and no battery. A lesson may say "the tower" and "the power button on
the front".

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

## Things that are true everywhere, and here

These are not Hyprland keybindings, so they are not in the table above — but
they are verified on this machine and lessons **should** teach them. They are
the "how computers work in general" half of the course.

| Fact | Verified how |
|------|--------------|
| `Ctrl` + `C` copies and `Ctrl` + `V` pastes in ordinary programs | Standard in every GTK and Qt program on this machine |
| `Ctrl` + `A` selects everything | Same |
| `Ctrl` + `Z` undoes the last thing | Same |
| `Ctrl` + `S` saves | Same |
| `Esc` closes a menu or a box without choosing anything | Same |
| `F2` renames the selected file in the file manager | Nautilus is installed |
| The `Delete` key sends the selected file to Trash | Nautilus is installed |
| `Tab` completes a half-typed command or filename in the terminal | The shell is zsh, with bash also installed; both complete on `Tab` |
| Pressing `Tab` twice lists every name that matches | Same |
| `ls`, `pwd`, `cd`, `mkdir`, `cat`, `cp`, `mv`, `rm` | All present; `cd` is a shell builtin |

The login shell is **zsh**. `bash` is also installed. Tab completion works in
both, so a lesson may say "press Tab" without qualification.

Do not delete a step merely because it is not in the keybinding table. The
table covers **window-manager** shortcuts. If a step uses one of the facts
above, it is fine.

## Software the course assumes, and whether it is here

Checked with `pacman -Q`, `flatpak list` and `command -v`. A lesson must not
tell the reader to open a program that is not installed.

| Program | Needed by | Installed? |
|---------|-----------|-----------|
| Nautilus (`Files`) | Basics | yes |
| `foot` terminal | The Terminal | yes |
| Chromium | Games, Arduino | yes |
| Omawrite | Basics, Spike | yes |
| LibreOffice Writer | Basics | yes |
| **Arduino IDE** | all 5 Arduino lessons | **NO** |
| **DOSBox** | Games: Keen and Wolfenstein | **NO** |
| **LEGO SPIKE app** | not used - replaced by Pybricks | no Linux build exists |
| Pybricks | all 3 Spike lessons | yes - it is a website, nothing to install |

There is no `~/Arduino` sketchbook folder either, because the IDE has never run.

### Pybricks, for the hub

LEGO publish no Linux SPIKE application, so the Spike lessons use **Pybricks**
instead. Verified against pybricks.com:

- It is a **website**, `code.pybricks.com`. Nothing is installed on the computer.
- It needs **Chrome, Edge or Chromium**, because it talks to the hub through
  Web Bluetooth. Chromium is installed here. It will not work in every browser.
- Linux is a supported platform.
- The SPIKE Prime hub is supported, listed as the **Prime Hub**.
- Installing Pybricks **replaces the LEGO firmware** on the hub. It is fully
  reversible from the same site: tools menu, *Restore official LEGO firmware*.
- The first install needs a **microUSB cable**. After that, programs go over
  Bluetooth with no cable.
- The language is **MicroPython**.

Bluetooth on this machine: controller `hci0` present, not blocked,
`bluetooth.service` active.

## The home folder

There is **no Desktop folder**. `XDG_DESKTOP_DIR` points at the home folder
itself, so the file manager sidebar does not list one. The sidebar shows Home,
Documents, Downloads, Music, Pictures, Videos and Trash.

## Terminal copy and paste

The terminal does not use `Ctrl+C` for copy — there, `Ctrl+C` stops whatever is
running. Copy is `Ctrl` + `Shift` + `C` and paste is `Ctrl` + `Shift` + `V`.
This catches adults out too, and it is worth saying plainly wherever it comes
up.
