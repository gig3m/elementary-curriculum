# Elementary Curriculum

A course for someone who has never used a real computer — written for a
ten-year-old moving from an iPad to a Linux desktop, and usable by anyone
teaching the same jump.

It is the content half of [omarchy-elementary](https://github.com/gig3m/omarchy-elementary),
an Omarchy shell plugin that renders these lessons in a window beside a
terminal. The plugin and the teaching are deliberately separate repos: you can
fork this one, rewrite every lesson, and point the plugin at your copy without
touching any code.

Nothing here is specific to that plugin, though. These are plain markdown files
and a JSON index — readable on GitHub, in Obsidian, or in any editor.

## The shape of the course

| Section | Lessons | What it is for |
|---------|---------|----------------|
| **Basics** | 9 | The floor. Mouse, windows, workspaces, files, folders, filenames, dialogs, drag-and-drop, right-click. |
| **The Terminal** | 4 | A light bridge, not a destination: the terminal as another window into the same files. |
| **Arduino** | 3 | Finding and handing off code someone else wrote. Not writing it. |
| **Spike** | 2 | Blocks he already knows, then the same ideas typed out. |
| **Games** | 4 | The payoff, and some computing history. |

Basics unlocks everything and is not optional — you cannot pick an Arduino
sketch, install a game, or use a terminal without knowing what a file is. The
Terminal depends on Basics. Arduino and Spike run in parallel after it. Games
sits at the end as the reward, and can be revisited whenever morale needs it.

## Status

Two lessons are written: **The Mouse** and **Filenames**. The other twenty are
placeholders that say so — the structure is real, the prose is not yet. Filenames
is the one to read first if you want the intended voice: short sentences, one
idea per heading, and a concrete "find it again tomorrow" test at the end
rather than a quiz.

## Layout

```
course.json          the index: sections, lessons, reading order
basics/*.md          lesson bodies
cli/*.md
arduino/*.md
spike/*.md
games/*.md
```

`course.json` is the only file whose location is fixed. Lessons live wherever
its `file` paths point.

A lesson's progress is stored by `section-id/lesson-id`, never by filename, so
files can be renamed and reordered freely. Changing an **id** is what resets a
lesson to unread — treat ids as permanent once anyone has read the course.

## Writing lessons

Plain markdown, plus three extensions the reader understands:

| Syntax | |
|--------|---|
| `==marked==` | Highlight — the thing on the page they must not miss |
| `> [!warning] Title` | Callout: an aside off the main thread |
| ```` ```bash ```` | A command to type, on its own selectable surface |

Full contract, including what does not render:
[docs/content-format.md](https://github.com/gig3m/omarchy-elementary/blob/main/docs/content-format.md).

A file may open with a `# Title` and carry YAML frontmatter; the reader drops
both, since it draws the title from `course.json`. They are kept so each lesson
still reads correctly on GitHub and in Obsidian.

## Using it

Point the plugin at this repo:

```bash
omarchy bar set elementary curriculum https://github.com/gig3m/elementary-curriculum.git
```

Or at a path to your own clone. A local path is read in place and never pulled, which
is the way to write lessons and see each save immediately.

## Licence

[CC BY 4.0](LICENSE) — fork it, rewrite it, teach with it. Attribution asked,
nothing else.
