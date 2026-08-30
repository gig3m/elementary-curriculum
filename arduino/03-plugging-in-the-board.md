# Plugging In the Board

Before you can send code to the Arduino, the board has to be joined to your computer by a cable. The code travels down it into the board's memory.

## The USB cable

The Arduino board has a **USB port** — a rectangular socket on one edge where a cable fits. The two ends of the USB cable are different shapes. The squarer end goes into the board. The flatter, wider end goes into the computer. Each end only fits its own socket, so if it will not go in, try the other.

Push each end in gently until it stops. There is no click — when it stops, it is in.

> [!machine] On your computer
> Your computer is a tower standing beside the desk. Its USB ports are the same rectangular slots you found on the board — there are some on the front and more on the back. Either will do. Plug the flatter end into one of them. That connection also powers the board.

## The board's address

Now the Arduino program has to find the board — its full name is the Arduino IDE, short for the window where you write and send code. It looks for a **port**, a name the computer gives the connection, like a mailbox address.

Open the **Tools** menu at the top of the program and look for **Port**. You should see a name like `/dev/ttyUSB0` or `/dev/ttyACM0`. Click it. ==Seeing a port is not enough — you have to click it to choose it.==

> [!machine] On your computer
> Open the program from the apps menu. Hold `SUPER` — the key with a logo on it, bottom row, just left of the space bar — and hold `Alt`, and press the space bar. That is the apps menu, where you type a program's name. `SUPER` on its own does nothing; it only works held down with another key.
>
> Then use the mouse. Click the word **Tools** at the top of the program, click **Port**, and click the port name.

## Finding the right port

If more than one port is listed, look for the one labeled `Arduino`. If none are, do this:

1. Click somewhere outside the menu to close it.
2. Unplug the cable from the computer, count to five, then plug it back in.
3. Open **Tools** and **Port** again.

The name that is there now, and was not before, is your board.

> [!question] Try it
> 1. Plug the squarer cable end into the board, the flatter end into the computer.
> 2. Open the Arduino program.
> 3. Open **Tools**, look at **Port**, and click the port.
> 4. Write its name down.

## When you're done

You know the board is connected when the **Port** menu shows a port. You are ready to send code once you have chosen it and know its name.
