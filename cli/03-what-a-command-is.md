# What a Command Is

In the file manager you click things. In a terminal, you type words to tell the computer what to do. What you type is called a **command**.

## How a command works

==You type a command, and nothing happens until you press `Enter`.== `Enter` is the wide key on the right of the letters. Until you press it you can keep typing, or rub letters out with `Backspace`. Press it, and the computer reads the line and does it.

One command lists the files in a folder. Another makes a new folder. A button can only do the one thing it was made for. A command does whatever word you type.

## One command at a time

The computer does that one thing and stops. It waits for you to type another. To do the same thing again, you type it again. A drawing app stays open and keeps taking clicks. A terminal takes one command and stops.

## The name and the target

The first word is the command's name. Any words after it are the **target** — the thing you want the command to work on.

```bash
mkdir robots
```

`mkdir` is the name, and it makes a new folder. `robots` is the target — the name the new folder gets.

Some commands need a target. Some do not. `ls` lists what is in the folder you are in, and `pwd` tells you which folder that is. Neither needs a target.

## When something goes wrong

If you type a command that does not exist, the computer says so. Spell it wrong and the same thing happens. There is no autocorrect. It takes what you typed literally.

> [!machine] On your computer
> Open a terminal with `SUPER` + `Return` (hold the key with the logo on it, near the space bar, and press `Return`). The short bit of text waiting there is the **prompt** — what the terminal shows when it is ready for you to type.

## Try it

1. Press `SUPER` + `Return` to open a terminal.
2. Type `pwd` and stop. Nothing happens yet. Press `Enter`. The computer prints the folder you are in.
3. Type `ls` and press `Enter` to see what is in that folder.
4. Type `mkdir robots` and press `Enter`, then `ls` again. The new folder is there.
5. Press `SUPER` + `W` to close the window.

## When you're done

You should be able to type `pwd` in a terminal, press `Enter`, and see the answer without stopping to think about what happens in between. You should be able to say which word in `mkdir robots` is the name and which is the target.
