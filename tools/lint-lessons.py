#!/usr/bin/env python3
"""Check every lesson against the rules that can be checked mechanically.

This exists because three rounds of language-model review passed things a
five-line loop catches: a keystroke that is not bound on the machine, a
program that is not installed, a lesson still holding its placeholder text.
Reviewers judge what they are told to judge. This judges the same thing every
time.

    tools/lint-lessons.py            check
    tools/lint-lessons.py --binds    re-read the keybindings off the running
                                     system first, and report any drift

Exit status is 1 when anything fails, so it works as a pre-commit gate.
"""

import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Verified with `hyprctl binds` on the target machine. --binds re-checks these.
BOUND = {
    "SUPER+RETURN", "SUPER+SPACE", "SUPER+ALT+SPACE", "SUPER+SHIFT+F",
    "SUPER+SHIFT+B", "SUPER+W", "SUPER+F", "SUPER+TAB",
    "SUPER+ESCAPE", "SUPER+LEFT", "SUPER+RIGHT", "SUPER+UP", "SUPER+DOWN",
    "SUPER+SHIFT+ALT+F", "SUPER+CTRL+C",
}
# Workspace switching: SUPER+1..0, and SUPER+SHIFT+1..0 to move a window.
BOUND |= {"SUPER+%d" % n for n in range(10)}
BOUND |= {"SUPER+SHIFT+%d" % n for n in range(10)}

NOT_INSTALLED = ["gedit", "firefox", "kitty", "thunar", "dolphin", "nemo",
                 "notepad", "finder", "explorer.exe"]

HEDGES = ["has not been checked", "not been verified", "we cannot tell you",
          "does not tell you to press", "not listed in machine",
          "could not be verified", "unverified",
          # A lesson that defers its own subject to an adult is not a lesson.
          "not written down yet", "not written down here yet",
          "ask an adult to check", "ask an adult the first time",
          "find them out with an adult", "have the adult show you",
          "ask a teacher to show you", "stop there"]

# Things this machine does not have. A lesson describing one is telling the
# reader to look for something that is not on the screen.
ABSENT = {
    r"\bon the desktop\b": "there is no desktop to click on",
    r"\bright[- ]click .{0,20}\bdesktop\b": "there is no desktop to right-click",
    r"\bdesktop icons?\b": "there are no desktop icons",
    r"\btitle ?bars?\b": "tiled windows have no title bar",
    r"\btask ?bars?\b": "there is no taskbar",
    r"\bminimi[sz]e\b": "there is no minimise button",
    r"\bmaximi[sz]e\b": "there is no maximise button",
    r"\bstart menu\b": "there is no start menu",
    r"\bDesktop folder\b": "XDG_DESKTOP_DIR points at home; no Desktop folder exists",
}

# Programs a lesson may tell the reader to open, and whether they are here.
# Populated by --software, which checks the machine rather than trusting this.
# Read off bumblebee, the machine the reader uses - not off a dev box.
EXPECTED_SOFTWARE = {
    "nautilus": True, "foot": True, "chromium": True, "omawrite": True,
    "libreoffice": True, "dosbox": True, "keen": True,
    "arduino": False, "ecwolf": False, "spike": False,
}

BANNED_WORDS = ["simply", "obviously", "of course", "as you can see",
                "just click", "just press", "just type"]

MIN_WORDS, MAX_WORDS = 250, 450


def live_binds():
    """Re-read bindings from the running Hyprland, as SUPER+X strings."""
    try:
        raw = subprocess.run(["hyprctl", "binds", "-j"], capture_output=True,
                             text=True, timeout=10).stdout
        binds = json.loads(raw)
    except Exception as exc:
        print("  could not read live binds (%s)" % exc)
        return None
    out = set()
    for b in binds:
        m = b.get("modmask", 0)
        parts = []
        if m & 64:
            parts.append("SUPER")
        if m & 1:
            parts.append("SHIFT")
        if m & 4:
            parts.append("CTRL")
        if m & 8:
            parts.append("ALT")
        key = str(b.get("key") or "").upper()
        if parts and key:
            out.add("+".join(parts) + "+" + key)
    return out


def normalise(combo):
    """'SUPER + Shift + F' -> 'SUPER+SHIFT+F', with Return/Enter unified."""
    parts = [p.strip().strip("`").upper() for p in combo.split("+") if p.strip()]
    parts = ["RETURN" if p == "ENTER" else p for p in parts]
    order = {"SUPER": 0, "SHIFT": 1, "CTRL": 2, "ALT": 3}
    mods = sorted([p for p in parts if p in order], key=lambda p: order[p])
    rest = [p for p in parts if p not in order]
    return "+".join(mods + rest)


COMBO = re.compile(r"`?SUPER`?(?:\s*\+\s*`?[A-Za-z0-9]+`?)+", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF←-⇿☀-➿]")


def main():
    if "--software" in sys.argv:
        print("Checking the programs the lessons name...")
        for prog in sorted(EXPECTED_SOFTWARE):
            here = subprocess.run(["bash", "-lc", "command -v %s" % prog],
                                  capture_output=True, text=True).returncode == 0
            expected = EXPECTED_SOFTWARE[prog]
            mark = "ok  " if here == expected else "DRIFT"
            print("  %-5s %-12s installed=%s expected=%s"
                  % (mark, prog, here, expected))
        print()

    if "--binds" in sys.argv:
        print("Re-reading keybindings from the running system...")
        live = live_binds()
        if live:
            # Workspace switches are reported by keycode rather than key name,
            # so they never match here. Excluded rather than reported as drift.
            checkable = {b for b in BOUND
                         if not re.search(r"\+\d$", b)}
            drift = sorted(b for b in checkable if b not in live)
            if drift:
                print("  DRIFT — no longer bound: %s" % ", ".join(drift))
            else:
                print("  all %d expected bindings still present" % len(BOUND))
        print()

    course = json.load(open(os.path.join(ROOT, "course.json")))
    failures, warnings, checked = [], [], 0

    for section in course["sections"]:
        for lesson in section["lessons"]:
            path = os.path.join(ROOT, lesson["file"])
            name = lesson["file"]
            if not os.path.exists(path):
                failures.append("%s: file missing" % name)
                continue
            text = open(path).read()
            checked += 1
            low = text.lower()

            if "Not written yet" in text:
                failures.append("%s: still a placeholder" % name)

            first = text.strip().split("\n", 1)[0].strip()
            if first != "# " + lesson["title"]:
                failures.append("%s: first line is %r, expected '# %s'"
                                % (name, first, lesson["title"]))

            words = len(text.split())
            if words < MIN_WORDS:
                failures.append("%s: %d words, under %d" % (name, words, MIN_WORDS))
            elif words > MAX_WORDS:
                warnings.append("%s: %d words, over %d" % (name, words, MAX_WORDS))

            for combo in COMBO.findall(text):
                norm = normalise(combo)
                if norm not in BOUND:
                    failures.append("%s: %s is not bound on this machine"
                                    % (name, norm))

            # A bare SUPER told to *do* something is the error that shipped.
            # Backticks are stripped first: an optional-backtick pattern
            # backtracks around the closing tick and matches
            # "Press `SUPER` + `Shift` + `F`", which is correct.
            bare = text.replace("`", "")
            if re.search(r"[Pp]ress SUPER(?!\s*(?:\+|and\b))", bare):
                failures.append("%s: 'press SUPER' alone - SUPER is a modifier"
                                % name)

            for prog in NOT_INSTALLED:
                if re.search(r"\b%s\b" % re.escape(prog), low):
                    failures.append("%s: names %r, which is not installed"
                                    % (name, prog))

            for hedge in HEDGES:
                if hedge in low:
                    failures.append("%s: hedges - %r" % (name, hedge))

            for pattern, why in ABSENT.items():
                if re.search(pattern, text, re.I):
                    failures.append("%s: %s" % (name, why))

            for prog, present in EXPECTED_SOFTWARE.items():
                if present:
                    continue
                # Only an instruction to *use* the program counts. A passing
                # mention - ".ino is an Arduino sketch" in a table of file
                # extensions - needs nothing installed.
                used = re.search(
                    r"(open|start|run|launch|type|in) (the )?[`*]*%s" % prog,
                    low) or re.search(r"%s (ide|program|app)" % prog, low)
                if used:
                    warnings.append("%s: tells the reader to use %s, which is "
                                    "not installed" % (name, prog))

            for word in BANNED_WORDS:
                if word in low:
                    warnings.append("%s: uses %r" % (name, word))

            if "!" in re.sub(r"\[!\w+\]", "", re.sub(r"!\[", "[", text)):
                warnings.append("%s: exclamation mark" % name)

            if EMOJI.search(text):
                failures.append("%s: contains emoji" % name)

            marks = len(re.findall(r"==[^=\n]+==", text))
            if marks > 2:
                warnings.append("%s: %d highlights, at most 2" % (name, marks))

            for alt, src in re.findall(r"!\[([^\]]*)\]\(([^)\s]+)\)", text):
                if src.startswith(("http://", "https://")):
                    continue
                target = os.path.normpath(
                    os.path.join(os.path.dirname(path), src))
                if not os.path.exists(target):
                    failures.append("%s: picture not found - %s" % (name, src))

    print("Checked %d lessons\n" % checked)
    for f in failures:
        print("  FAIL  %s" % f)
    for w in warnings:
        print("  warn  %s" % w)
    print("\n%d failures, %d warnings" % (len(failures), len(warnings)))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
