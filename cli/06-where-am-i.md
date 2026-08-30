# Where Am I?

You already know `pwd`. You type it, you press Enter, and the terminal answers with something like `/home/elliot/Downloads`. That answer is a **path** — the same kind of path the file manager shows at the top of its window. This lesson is about reading one.

**pwd** is short for "print working directory". Here *print* means write it on the screen, not on paper, and *working directory* is another name for the current directory you just learned. ==pwd tells you which folder the terminal is in right now.==

## Slashes separate folders

A path is a list of folder names with a slash between each one. Read the path from left to right. Each name is a folder inside the one before it. In `/home/elliot/Downloads`, `Downloads` sits inside `elliot`, and `elliot` sits inside `home`. The last name is the folder you are in.

## The slash at the front

Look at the very start of the path. `/home` begins with a slash and has nothing before it. That first slash is a folder too. It is the one folder that holds everything else on the computer. It has no name of its own, so people call it **root**. Every path starts there.

## The same place, two ways

The file manager writes `Home / Documents / Photos`. The terminal writes `/home/elliot/Documents/photos`. Those are the same place, written two ways. `Home` is the folder named after you — `elliot` in the path. The file manager leaves off root and the `home` folder above your own, because you rarely need to think about them.

> [!machine] On your computer
> Hold down the `SUPER` key (the key with the logo on it, on the bottom row just left of the space bar). While holding it, press `Return`. A terminal window appears. When you see the cursor, it is ready for you to type.

## Try it

1. Type `pwd` and press Enter. Read the path out loud, saying "inside" wherever you see a slash.
2. Count the names in the path. That is how many folders deep you are.
3. Open the file manager. Follow the path from Home, one folder at a time, double-clicking each name pwd printed. You end up in the same folder.

## When you're done

You can look at any path and say which folder is inside which. You can take a path the terminal printed and double-click your way to that same folder with the mouse.
