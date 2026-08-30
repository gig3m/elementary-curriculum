# What Uploading Does

The code you write is saved on the computer's drive. The Arduino board is plugged in, but it does not see that code. Uploading is how you send it: the code goes to the board, and the board remembers it.

## Code stays where you put it

When you write a letter on paper, the paper stays in one place. If someone wants to read it, you have to hand them the paper. Code is the same. Your code sits on the computer's drive. The board has its own memory. You have to send the code over the cable to that memory. Until you do, the board sits there doing nothing.

## Uploading sends the code

When you upload, the computer reads the code from the file. Then it sends the code over the cable to the board. The board stores it in its own memory. This takes a few seconds.

==Once the code is on the board, it stays there. Unplug the computer and the board still runs it.==

## Try it

1. In the Arduino IDE — the program you write code in — click the word **File** at the top left of the window, then **Open**, then find your `.ino` file. If you cannot find it, click **File**, then **Examples**, then **01.Basics**, then **Blink**.
2. Check that the code is showing in the big white area.
3. Click **Tools** at the top of the window. Board should say the name of your board, and Port should show the port name you wrote down last time. If either is empty, click it and pick the one there.
4. Click the arrow button to upload.
5. Wait for the words "Done uploading".

> [!machine] On your computer
> You open a program from the apps menu. Hold `SUPER` (the key with the logo on it, on the bottom row just left of the space bar) and `Alt`, and press `Space`. The apps menu opens. Type the program's name, then press `Enter`. `SUPER` on its own does nothing — it is only ever held down while you press another key.
>
> The upload button is an arrow pointing to the right. It is in the row of small buttons across the top of the window, near the left end.
>
> Messages scroll down the black strip along the bottom of the window. If red words appear instead, nothing is broken — the board just did not answer. The next page is about exactly that.

## When you're done

You should be able to open your code file in the Arduino IDE and send it to the board. You should know the board keeps its own copy. Tomorrow, unplug the board and plug it back in. It should do the same thing as before.
