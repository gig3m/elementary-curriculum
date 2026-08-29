# Looking Around

When you open the file manager, you can pick any folder you want. When you open the terminal, you start inside one specific folder. Every command you type works on the folder you are in.

## Where you are

Right now in the terminal, you are in a specific folder. You can't see a window showing it, but you can ask the computer to tell you where you are.

The command `pwd` is short for "print working directory" — *directory* is the computer's older word for folder, so it means *print the folder I am in*. The computer answers with something like `/home/kyle`. The slashes separate one folder from the next, and the first slash means the whole computer. So `/home/kyle` reads as: the whole computer, then the folder called `home`, then the folder called `kyle` inside it.

> [!machine] On your computer
> Type `pwd` and press `Enter`. You will see `/home/` and then your own username.

## What's in this folder

The command `ls` means "list". It shows you everything in the folder you are in. You see files and folders mixed together. This is the same list you would see in the file manager — the terminal is showing you the same folder a different way. The file manager calls that folder Home. `Home` and `/home/kyle` are two ways of writing the same folder.

==The terminal and the file manager are looking at the same folders. Only the way they show them is different.==

> [!machine] On your computer
> Type `ls` and press `Enter`. You will see a list of the files and folders you made. If nothing appears, the folder is empty. That is an answer, not an error.

> [!machine] On your computer
> To open the file manager, press `SUPER` (the key with the logo on it), type `files`, and press `Enter`.

## Try it

1. Open a terminal with `Super + T` (hold the key with the logo on it and press `T`).
2. Type `pwd` and press `Enter`. Write down what it says.
3. Type `ls` and press `Enter`. Look at the list.
4. Open the file manager. It opens in your Home folder — that is the same folder `pwd` called `/home/kyle`. Compare its list to what `ls` showed you.

## When you're done

You should know that the terminal is inside a folder, the same way the file manager is showing you a folder. You should know that `pwd` tells you where you are, and `ls` shows you what is in that place. The terminal is not magic — it is the same computer you already know how to use.
