# Running Commander Keen

Commander Keen is the game you downloaded two lessons ago. Now you start it.

## What Commander Keen is

Commander Keen is a **platformer**, a game where you guide a small character along ledges, jumping over gaps. It came out in 1990. When it starts, you see a boy in a green helmet standing on a hillside of blue and yellow blocks.

Before games like this, computers were tools for work. Keen was so good that people bought a computer just to play it.

## Getting the game out of the box

The file in your Games folder is a `.zip` — a box with the game squeezed inside. A program cannot run inside the box. Unpacking it is called **extracting**.

## Starting a program from the terminal

The terminal is a place where you type commands instead of clicking buttons. ==Typing a program's location in the terminal starts that program.==

Keen was made for **DOS**, the system computers used before Windows, so it cannot run here by itself. Your computer has a program called **DOSBox** that pretends to be a DOS computer. You type `dosbox` first, then the folder the game lives in.

> [!machine] On your computer
> Hold the SUPER key (the key with the logo on it, near the space bar). While holding it, press `T`. A terminal opens. Type this exactly:
>
> ```bash
> dosbox /home/kyle/Games/keen
> ```
>
> Press `Enter`. A black window opens showing `Z:\>`. Type `keen` and press `Enter`.

> [!warning] If the terminal answers "No such file or directory"
> The game is not in that folder. Nothing is broken. Open the file manager, open your home folder, open Games, and check that a folder named `keen` is there with files inside. Then type the command again.

## Try it

1. Open the file manager and open your Games folder.
2. Right-click the `.zip` file and choose **Extract Here**. A new folder appears beside it.
3. Right-click that new folder, choose **Rename**, and name it `keen`.
4. Press SUPER and `T` to open a terminal.
5. Type `dosbox /home/kyle/Games/keen` and press `Enter`.
6. Type `keen` in the black window and press `Enter`.
7. Move with the left and right arrow keys. `Ctrl` (bottom left corner of the keyboard) makes Keen jump. `Alt` (just right of `Ctrl`) makes him bounce on his pogo stick.
8. Press `Esc`, then `Y`, to quit the game.

## When you're done

You should be able to start Commander Keen on your own. A program is a file in a folder, and naming that folder in the terminal is enough to start it.
