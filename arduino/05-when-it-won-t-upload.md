# When It Won't Upload

The Arduino IDE sometimes stops uploading and shows red text at the bottom of the window. The code did not make it to the board, and the red text tells you why.

## When upload fails

The red text is the computer explaining what went wrong. It says one of three things: your board cannot be found, your code has a mistake, or your file is not where the Arduino IDE expected it.

## Finding code from somewhere else

People put example code on the internet for almost any sensor — a part that measures something, like heat or light. A shared sketch is a file ending in `.ino`. It has to live in your **sketchbook folder**, where the Arduino IDE keeps your code.

> [!machine] On your computer
> Click `File` at the top of the Arduino IDE window, then `Preferences`. Near the top it says "Sketchbook location". Write that down, then click `OK` to close the window.
>
> Press `SUPER` (the key with the logo on it), type `files`, and press `Enter`. Open `Downloads`. Drag the `.ino` file into your sketchbook folder. Or right-click it, choose `Cut`, open your sketchbook folder, right-click empty space, and choose `Paste`.

## Reading the error

When the Arduino IDE finds a mistake, it stops at that line and says what is wrong. Sometimes the message uses words you do not know yet. That is normal.

If it says something like `expected }` — that curly mark is called a brace — look it up on the internet. Other people have hit the same error.

> [!machine] On your computer
> Press `SUPER`, type `chromium`, and press `Enter`. The web browser opens. Click the wide bar across the top, type the error message, and press `Enter`.

If it says the board is not found, check the USB cable. Then find `Tools` along the top of the Arduino IDE window and click it. In the list, find `Board`. Click the name printed on your board itself — for example `Arduino Uno`.

> [!warning] Error messages are information, not failure
> ==The red text is telling you what to fix — read it before you change anything.==

## Try it

1. Ask a teacher for a sketch, or search the internet for `Arduino example`.
2. Move the file into your sketchbook folder.
3. In the Arduino IDE, click `File`, then `Open`. Find your sketch in the sketchbook folder, click it once, and click `Open`.
4. Upload it. If it fails, read the red text.
5. If the board is not found, check the cable and the `Tools` menu.
6. If the code has a mistake, look the message up.

## When you're done

You should be able to upload someone else's code, and read what the error is telling you.
