# The Same Thing, Typed

Pybricks is on the hub. Now you write a program by typing it, and watch the hub do what you typed.

## Connecting without a cable

The cable was only for the install. From now on the browser talks to the hub over **Bluetooth** — a radio link between two things sitting near each other, with no wire.

> [!machine] On your computer
> Hold `SUPER` and `Shift` and press `B` for the browser, then go to `code.pybricks.com`.
>
> Turn the hub on by pressing its round button. On the website, click the Bluetooth button and pick your hub from the list that appears.

## What a Python program looks like

Here is a real one. It makes the light on the hub go red five times.

```python
from pybricks.hubs import PrimeHub
from pybricks.parameters import Color
from pybricks.tools import wait

hub = PrimeHub()

for i in range(5):
    hub.light.on(Color.RED)
    wait(1000)
    hub.light.off()
    wait(500)
```

Read it a line at a time. The three `from` lines fetch the parts of Python that know about hubs, colours and waiting. `hub = PrimeHub()` says which hub you mean, and gives it the short name `hub`. `for i in range(5):` means *do the next lines five times*.

Then four instructions, in order: light on, wait, light off, wait. ==`wait(1000)` waits one thousand milliseconds, and a millisecond is a thousandth of a second — so that is one second.==

Those four lines are pushed in from the left. The spaces are not decoration. They are how Python knows which lines belong to the `for`.

## Try it

1. Connect the hub over Bluetooth.
2. Type the program above, exactly, including the spaces at the start of the four indented lines.
3. Press the run button. The hub light blinks red five times.
4. Change `wait(1000)` to `wait(200)` and run it again. The blinking is faster.
5. Change `Color.RED` to `Color.GREEN` and run it again.

> [!question] One more
> Add `hub.speaker.beep()` on its own line after `hub.light.on(Color.RED)`, lined up with it. Run it. The hub beeps each time the light comes on.

## When you're done

You should be able to type a short program, run it, change one number, and predict what changes. That is the whole loop, and it is the same loop programmers use all day.
