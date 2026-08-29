# How to write a lesson

The reader is a ten-year-old who has used an iPad and never a real computer.
He is bright. He is not stupid, and he is not a baby. Write for someone who can
follow an argument but has no vocabulary yet.

Two rules decide everything else:

1. **A lesson must be complete.** After reading it, he can do the thing with
   nothing else open — no adult filling in a missing step, no guessing at a
   word. If a lesson mentions a key, a menu, or a button, it says where it is.
2. **A lesson must be readable by him.** Short sentences. Ordinary words. Every
   new term defined the first time it appears, in the same sentence.

## Shape

```markdown
# The Title

One or two sentences saying what this is and why he should care. Concrete, not
abstract. Never "In this lesson we will learn about..."

## A heading that names a real thing

Prose. Two to four sentences per paragraph.

> [!machine] On your computer
> The specific keystroke or menu on his actual machine.

## Try it

1. A numbered step.
2. Another one.

## When you're done

One or two sentences on what he should now be able to do. A test he can apply
to himself, not a quiz.
```

Between 250 and 450 words. Under 250 and it is a stub; over 450 and he stops
reading.

## Voice

**Do:**

- Second person. "You click it." Not "the user clicks it."
- Present tense.
- Short sentences. If a sentence has two commas, cut it in two.
- Concrete nouns. "The little arrow", not "the cursor indicator".
- Say the thing, then say why. "Right-click means *what else can I do with
  this?*" — the meaning, not just the mechanic.
- Compare to the iPad where it genuinely helps, then move on. He knows tablets.
- Admit when something is odd. "This one is strange, and everyone trips on it."

**Do not:**

- No "simply", "just", "obviously", "of course", "as you can see".
- No exclamation marks. No "Great job!". No cheerleading. He can tell.
- No emoji.
- No jargon before its definition. Never "directory" before "folder" is taught.
- No forward references to lessons he has not read. Check what comes before.
- No metaphors that need their own explanation. "A folder is like a box" is
  fine. "The filesystem is a tree" is not — he has not seen a tree diagram.
- Do not tell him something is easy. If he then finds it hard, you have told
  him he is stupid.

## Teaching both computers

Every lesson teaches **how computers work in general** and **how this one works
in particular.** Keep them apart:

- The general idea goes in the prose. It stays true on any computer.
- The specific keystroke goes in a `> [!machine] On your computer` callout.

His machine runs **Omarchy**: Linux with the Hyprland window manager. Windows
tile side by side rather than floating and overlapping; there are no title
bars, no desktop icons and no taskbar; most things are done with the keyboard.

**Every keystroke and program name you write must come from
[machine.md](machine.md).** That file was read off the running system. Do not
recall a keybinding, do not reason one out, and do not copy one from another
lesson — lessons have been wrong. If what you need is not in machine.md, leave
it out and say the step is missing rather than inventing it. A wrong first
keystroke teaches a child that the instructions lie, and he is right.

## Markdown you may use

| Syntax | Use it for |
|--------|-----------|
| `## Heading` | Sections. Name a real thing, not "Overview". |
| `**bold**` | A term being defined, once. |
| `*italic*` | A word being emphasised in speech. |
| `` `code` `` | Anything he types or a filename. |
| `==highlight==` | **The one thing in the lesson he must not miss.** At most one or two per lesson, or it stops meaning anything. |
| `> [!machine] On your computer` | The specific keystroke on his machine. |
| `> [!warning] A real sentence` | Something that will actually bite him. |
| `> [!question] Try it` | An exercise, when it does not deserve its own `## Try it`. |
| ` ```bash ` | A command to type. Never more than a few lines. |
| Tables | Only for genuine lookups, like a list of extensions. |

Do **not** use images. Write `![...]()` only if the file genuinely exists in
this repo — a lesson that references a picture nobody has drawn renders as a
missing-file error.

Start the file with `# The Title` exactly matching the title in `course.json`.
The reader strips it, so it appears once on screen and once on GitHub.

## Before you commit

Run the linter. It checks what can be checked without judgement — every
`SUPER` combination against the real keybindings, program names against what is
installed, placeholder text, word count, missing pictures, emoji, hedging:

```bash
tools/lint-lessons.py           # check
tools/lint-lessons.py --binds   # and re-read the keybindings off this machine
```

It exists because three rounds of model review passed defects it catches on
every run.

## The two written lessons

`basics/02-the-mouse.md` and `basics/09-filenames.md` are the reference. Read
both before writing. Match their rhythm, their heading style, and their habit
of ending on something he can check for himself tomorrow.
