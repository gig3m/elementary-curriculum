# What a Command Is

On the desktop you click things. In a terminal, you type words to tell the computer what to do. What you type is called a **command**.

## How a command works

==A command is something you type, and pressing `Enter` sends it.== The computer reads it and does it. One command lists the files in a folder. Another makes a new folder. Another shows what day it is.

A button can only do the one thing it was made for. A command does whatever word you type.

## One command at a time

When you type a command and press `Enter`, the computer does that one thing and stops. It waits for you to type another command. The computer does not remember what you typed. To do the same thing again, you type it again. There is no menu that says "last command."

A drawing app stays open. You keep clicking, and it keeps waiting. A terminal is not like that. It takes one command and stops.

## The name and the target

The first word is the command's name. Any words after it are the **target** — the thing you want the command to work on.

```bash
echo hello
```

`echo` is the name, and it prints something. `hello` is the target, the thing it prints. Type that line and the word `hello` comes straight back.

Some commands need a target. Some do not. `date` needs none, because there is only one thing it can tell you.

## When something goes wrong

If you type a command that does not exist, the computer tells you it does not understand. Spell it wrong and the same thing happens. There is no invisible autocorrect. The computer takes what you typed literally.

> [!machine] On your computer
> Open a terminal with `SUPER` + `Return` (hold the key with the logo on it, down near the space bar, and press `Return`). The short bit of text waiting there is the **prompt** — what the terminal shows when it is ready for you to type.

## Try it

1. Press `SUPER` + `Return` to open a terminal.
2. Find the prompt — the short bit of text sitting there, waiting.
3. Notice that nothing happens until you type. The terminal is not doing anything on its own.
4. Press `SUPER` + `W` to close the window when you are finished looking.

## When you're done

You should be able to type `date` in a terminal, press `Enter`, and see the result without thinking about what happens in between. You should be able to say which word in `echo hello` is the name and which is the target.
