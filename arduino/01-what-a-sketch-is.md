# What a Sketch Is

A **sketch** is code that tells an Arduino what to do. Sometimes you write it. To start with, you will use sketches that somebody else has already written. Your Arduino is a little computer that does not think on its own. It waits for instructions. Then it follows them over and over, until you give it different ones.

## Code lives in a sketch

Code is text. You type instructions using words you can read. When those instructions are uploaded to your Arduino, the board reads them and does what they say. The sketch is where the instructions live.

Think of it like a recipe. A recipe is text that tells someone what to do: mix this, heat that, stir it. A sketch tells the Arduino what to do: turn this light on, wait for a second, turn it off, wait, repeat.

## A sketch is a file with `.ino` on the end

You already know that files have names and extensions. A sketch is stored in a file that ends with `.ino`. That extension tells the computer this is Arduino code. `blink.ino` means: Arduino code, in a file called blink.

## The sketch stays on your computer until you send it to the board

A sketch sits on your computer as a file, the same as any other file. When it is ready, you upload it to the Arduino. Uploading means sending the code from your computer to the board's own storage, so it remembers the code. After that, the board runs the code whenever it has power. It does not need your computer any more.

==If you change the code, the board still runs the old version until you upload the new version.==

> [!machine] On your computer
> Hold `SUPER` and press `Shift` and `F` to open the file manager. `SUPER` is the key with a logo on it, on the bottom row just left of the space bar. Hold it down while you press the other keys. The file manager is the window where you look through your files, and a sketch is one of the files in there.

> [!question] Try it
> Open the file manager with `SUPER` + `Shift` + `F` and look at what is in there. Say out loud which of those things is a sketch and which is a folder. A sketch has `.ino` on the end. A folder does not.

## When you're done

Point at the board and say what is stored in it. Point at the file and say what is stored there. If those are two different answers, you have it.
