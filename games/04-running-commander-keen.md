# Running Commander Keen

Commander Keen is already on your computer, in your Games folder. This lesson
starts it from the terminal.

## What Commander Keen is

Keen is a **platformer** — a game where you guide a small character along
ledges, jumping over gaps. It came out in 1990. When it starts, you see a boy
in a green helmet on a hillside of blue and yellow blocks.

Before games like this, most people thought of a computer as a tool for work.
Keen was good enough that people bought a computer to play it.

## A game made for a computer that no longer exists

Keen was written for **DOS**, the system computers used before Windows. DOS is
gone, so the game cannot run here on its own.

Instead your computer runs **DOSBox**, a program that pretends to be an old DOS
computer. Keen runs inside the pretend computer without knowing anything has
changed. ==Old programs keep working because something new pretends to be the
old thing they expect.==

## One word starts it

You do not have to know where the game lives or which file inside it to run.
Somebody wrote a short program called `keen` that knows all that. You type its
name and press `Enter`.

> [!machine] On your computer
> Hold `SUPER` and press `Return` to open a terminal. Then type this and press
> `Enter`:
>
> ```bash
> keen
> ```
>
> DOSBox opens in its own window and Keen starts. Use the arrow keys to walk,
> `Ctrl` to jump and `Alt` to pogo. Press `Esc` to leave the game.
>
> When you have finished, close the window with `SUPER` + `W`.

> [!warning] If the terminal says `command not found`
> Check your spelling. It is four letters, all lower case, with nothing after
> it. Nothing is broken — the terminal takes what you type literally, and it
> did not recognise the word.

## Try it

1. Hold `SUPER` and press `Return` to open a terminal.
2. Type `keen` and press `Enter`.
3. Walk right with the arrow keys until you reach a ledge, then jump with
   `Ctrl`.
4. Press `Esc` to quit, then close the window with `SUPER` + `W`.
5. Open it once more, this time typing only `kee` and pressing `Tab` to let the
   terminal finish the word for you.

## When you're done

You should be able to start a game by typing one word in a terminal, and say
why a program from 1990 needs DOSBox to run on a computer built this decade.
