# Sound Pad

An instrument with precise rotary encoders for volume and frequency/pitch control.

Will have a custom PCB and a custom case. Will also have keyboard switches akin to a macro pad, so it it multi use. e.g. could be used as an instrument, sound board, synth, macro pad etc.

## Repo layout

All files needed to replicate it can be found in .\hardware. This includes the Gerber, schematic and PCB design files. \images contains images used in the documentation. Aside from the readme, other files are cloned from Half Life.


## PCB Design
Has a fairly simple PCB designed mainly to connect keyboard switches to a microcontroller. Namely a rp2040 zero.

It is fully compatiable with the sound pad case and the older audio macro pad case.

The EasyEDA project .zip file can be found [here](hardware/EasyEDA_Project.zip).
The [Schematic](hardware/Schematic.sch), [PCB Design](hardware/PCB_Design.json) and [Gerber](hardware/Gerber.zip) file can also be found in [hardware](hardware/)

### Schematic

A fairly simple schematic so could be wired by hand. but would need some way to attach the switches.

![Schematic](images/Schematic.png)

### PCB Render

PCB is under 100mm x 100mm so qualifies for the JLCPCB $4 prototype discount

![PCB Routing](images/PCB_routing.png)

Routed so that there are no vias underneath the rp2040 zero, so it can be directly soldered on.

![PCB render](images/PCB_render.png)

All external pins are also labelled for easier usage.

## Case

Is a compact single piece case. Holds a 2 row set of 4 keyboard switches, and has a sloped upper shelf/plate for two rotary encoders and a screen. 

Would be a similar price to bet from printing-legion, but much weaker. And would likely require another redeign to thicken everything. And make everything less compact.

Files: [STEP file](hardware/Case.step) and [Fusion 360 file (.f3z)](hardware/Sound%20Pad.f3z)

Sound Pad case - newer version with Linear potentiometers
![Case render](images/Case.png)

Audio Macro Pad case - older version
![Case render](images/Case-old.png)

## Code

Coded in CircuitPython as it supports all the features of the device the best. [code.py](code/code.py). Will require initially flashing the rp2040 zero with circuit python, but after that, its much easier than any other options.

Also has a barebones pin def in [main.cpp](code/main.cpp)


## BOM

Will total less than $100 for 2 pads. 1 for each hand - theyll just be duplicates.

| Item | Description | Cost | Link |
|---|---|---:|---|
| Keyboard Switches | Connecting the PCB and keycaps | $9.39 | [AliExpress](https://www.aliexpress.com/item/1005006376024657.html) |
| Keycaps | Going on top of the switches | $8.44 | [AliExpress](https://www.aliexpress.com/item/1005009364428646.html) |
| Encoder knobs | Going on the EC11's | $6.84 | [AliExpress](https://www.aliexpress.com/item/1005006063377230.html) |
| 5pcs EC11 | Rotary encoding | $2.83 | [AliExpress](https://www.aliexpress.com/item/100000056483250.html) |
| Screen | Displaying things | $5.52 | [AliExpress](https://www.aliexpress.com/item/32709141534.html) |
| RP2040 Zero | Controlling everything | $8.03 | [AliExpress](https://www.aliexpress.com/item/1005012511141182.html) |
| PCB | Connecting everything | $4.00 | [JLCPCB](https://jlcpcb.com) |
| Case | Housing everything | $18.18 | [JLC3DP](https://jlc3dp.com) |
| Silicon feet | So it doesn't slip or mark on a table | $3.01 | [AliExpress](https://www.aliexpress.com/item/1005006863717829.html) |
| Fader knobs | To go on the linear potentiometers | $2.93 | [AliExpress](https://www.aliexpress.com/item/1005006305568808.html) |
| 60mm Fader B10K | Changing volume or pitch etc. | $9.25 | [AliExpress](https://www.aliexpress.com/item/1005009375810589.html) |
| USB C to A cable | Connecting them to the PC | $7.76 | [AliExpress](https://www.aliexpress.com/item/1005007295024310.html) |
| Tax & Shipping | For the whole order | $10.00 | — |
| | | | |
| **Total** | | **$96.18** | |

Will have slightly different cart screenshots due to coupons etc. But will be roughly $96.18.