# Making a Folder

A folder holds files. In the file manager, you double-click a folder and it shows you what is inside. In the terminal, the folder is still there. You see it as text instead of a window. You make folders in both places, except in the terminal you type a command.

## What mkdir does

The **command** is called `mkdir`, which stands for "make directory". In the terminal, a folder is also called a **directory**. They mean the same thing. When you type `mkdir` and give it a name, the computer creates an empty folder with that name in the current directory.

```bash
mkdir my-project
```

This makes a folder called `my-project` in the current directory. The folder exists. You can see it if you use `ls` to list what is in the current directory. You can move files into it.

## Going inside it

The command `cd` means "change directory". Type `cd` and a folder name, and the terminal moves inside that folder. That folder becomes the current directory.

```bash
cd my-project
```

Now `pwd` shows a path ending in `/my-project`, because that is where you are.

## Naming your folder

Name your folder so you will know what is in it tomorrow. Pick a name that says what is inside. `my-project` is better than `folder2`. `lights-for-the-robot` is better than `stuff`.

You can use letters, numbers, and hyphens in a folder name.

> [!warning] A space splits the name in two
> Type `mkdir my project` and the computer makes *two* folders. One is called `my`. One is called `project`. Neither one is what you wanted.
>
> ==Never put a space in a folder name. Use a hyphen instead.==

> [!machine] On your computer
> Hold down the `SUPER` key (the key with the logo on it, on the bottom row just left of the space bar) and press `Return`. A terminal window appears. The prompt is the blinking line where you type.

Once the terminal is open, type this command and press `Enter`:

```bash
mkdir my-first-folder
```

Then type `ls` and press `Enter` again. You will see the folder you made, listed with the other files.

## Try it

1. Hold `SUPER` and press `Return` to open the terminal.
2. Type `mkdir projects` and press `Enter`.
3. Type `ls` and press `Enter` to see it in the list.
4. Type `cd projects` and press `Enter` to go inside that folder.
5. Type `pwd` and press `Enter`. The path on the screen now ends in `/projects`.

## When you're done

You should be able to make a folder with `mkdir`, see it with `ls`, and go inside it with `cd`. Tomorrow, make a folder and put a file in it without asking for help.
