# Tab, and Getting Unstuck

Sooner or later you will type something into the terminal and nothing will work. That happens to everyone, and there are a few calm things to do about it.

## Completing commands and filenames

In the terminal, you type commands and filenames. Typing a long name in full is slow, and one wrong letter means the computer does not find what you meant. So the terminal finishes names for you.

Type the first few letters and press `Tab`. ==If only one name starts that way, the terminal fills in the rest.== That saves typing, and it tells you the computer recognises the name. If nothing appears, no name matches what you typed — worth knowing before you press Enter.

Sometimes several names start the same way. Press `Tab` twice and it lists every name that matches. Type one more letter to say which you meant, then press `Tab` again.

## Getting unstuck

The first useful move when you are stuck is to get back to a clean, empty line and start again. Nothing you type has happened until you press Enter. Until then the line is only a draft, and throwing it away costs nothing.

> [!machine] On your computer
> The terminal opens with `SUPER` + `Return`. `SUPER` is the key with a logo on it, on the bottom row just left of the space bar. Hold it down and press Return.
>
> In the terminal, `Ctrl` + `C` does not copy. It stops whatever is running. Copy is `Ctrl` + `Shift` + `C` and paste is `Ctrl` + `Shift` + `V`. This one is strange, and everyone trips on it.

## Try it

1. Hold `SUPER` and press `Return`. A terminal window opens.
2. Type `pw` and press `Tab`. It finishes as `pwd`. Press Enter and it prints the folder you are in.
3. Type `c` and press `Tab` twice. You get a list of every command starting with `c`.
4. Type a few letters of nonsense. Do not press Enter. Nothing has happened yet.
5. Hold `Ctrl` and press `C`. In the terminal that stops whatever is going on. It does not copy, whatever it does elsewhere.
6. Now copy properly: `Ctrl` + `Shift` + `C`. Paste it back with `Ctrl` + `Shift` + `V`.
7. When you are done, hold `SUPER` and press `W` to close the window.

## When you're done

You should be able to open a terminal, let `Tab` finish a name you have half typed, and ask with a second `Tab` what your choices are. You should also be able to throw away a line you do not want, and remember that copying there needs Shift too.
