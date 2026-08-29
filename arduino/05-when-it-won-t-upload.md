# When It Won't Upload

The Arduino IDE sometimes stops uploading and shows red text at the bottom of the window. The code did not make it to the board, and the red text tells you why.

## When upload fails

The red text is the computer explaining what went wrong. It says one of three things: your board cannot be found, your code has a mistake, or your file is not where the Arduino IDE expected it.

## Finding code from somewhere else

People put example code on the internet for almost any sensor — a part that measures something, like heat or light. A shared sketch is a file ending in `.ino`. It has to live in your **sketchbook folder**, where the Arduino IDE keeps your code. Ask a teacher to show you which folder that is, and write the name down.

> [!machine] On your computer
> Hold `SUPER` and `Shift` down and press `F`. That opens the file manager. `SUPER` is the key with the logo on it, on the bottom row just left of the space bar. It does nothing on its own — it is always held down while you press another key.
>
> There is a second way, if you would rather type the name. Hold `SUPER` and `Alt` down and press `Space`. That opens the apps menu. Type `Files` with a capital `F` and press `Enter`.
>
> Open `Downloads`. Drag the `.ino` file into your sketchbook folder.

## Reading the error

When the Arduino IDE finds a mistake, it stops at that line and says what is wrong. Sometimes the message uses words you do not know yet. That is normal.

If it says something like `expected }` — that curly mark is called a brace — look it up on the internet. Other people have hit the same error.

> [!machine] On your computer
> Hold `SUPER` and `Shift` down and press `B`. The web browser opens. It is called Chromium. Click the wide bar across the top, type the error message, and press `Enter`.
>
> You can also open it from the apps menu: `SUPER` + `Alt` + `Space`, type `Chromium`, press `Enter`.

If it says the board is not found, check the USB cable at both ends. Then check that the Arduino IDE is set to the same board you are holding — the name is printed on the board itself, for example `Arduino Uno`. Ask a teacher to show you where that setting is the first time.

> [!warning] Error messages are information, not failure
> ==The red text is telling you what to fix — read it before you change anything.==

## Try it

1. Ask a teacher for a sketch, or search the internet for `Arduino example`.
2. Move the file into your sketchbook folder.
3. Open the sketch in the Arduino IDE.
4. Upload it. If it fails, read the red text.
5. If the board is not found, check the cable and the board setting.
6. If the code has a mistake, look the message up.

## When you're done

You should be able to upload someone else's code, and read what the error is telling you.
