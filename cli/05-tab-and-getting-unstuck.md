# Tab, and Getting Unstuck

There is one key that finishes your typing for you. It is called Tab, and it is also the thing to press when you are stuck.

## Completing commands and filenames

In the terminal, you type commands and filenames. If you type the beginning and then press Tab, the computer finishes it for you. If there is only one thing that starts with what you typed, it fills in the rest. If there are many things, it shows you a list of them.

This saves you from typing the whole word, and it tells you whether the computer found what you meant. If Tab does nothing, you typed it wrong. If Tab shows a list, pick the one you meant.

## Getting unstuck

When you are lost, Tab helps you see what is there. Press it twice and it shows you every name that starts the way you have typed so far.

> [!warning] Tab twice on an empty line asks you a question
> If you press Tab twice with nothing typed, the terminal asks whether to show thousands of names. Press `n` for no.

If you get stuck and nothing is working, try Tab. ==Tab never breaks anything.== It only shows you what the computer thinks you meant.

> [!machine] On your computer
> The Tab key is on the left side of the keyboard, above the Caps Lock key.

## Try it

1. Open the terminal.
2. Type `ls` and press Enter. Read the list of names it prints. Pick one and remember its first two letters.
3. Type `ls`, press Space, type those two letters, and press Tab. The computer should finish the name.
4. If nothing happened, no file or folder starts with those letters. Try different letters.
5. Type `ls`, press Space, type the same two letters again, then press Tab twice. A list appears showing every file and folder that starts that way.
6. Type `echo` and press Tab twice. You will see the names that start with `echo`. Then press Enter. `echo` prints back whatever you type after it, so an empty one prints an empty line.
7. If you want to throw away the line you are typing, hold the Ctrl key (bottom left of the keyboard, labelled Ctrl) and press C. In the terminal this does not copy. It cancels the line and gives you a fresh one. This one is strange, and everyone trips on it.

## When you're done

You should be able to finish a filename with Tab, and to press it twice to see what is available. You should also know that Tab never breaks anything.
