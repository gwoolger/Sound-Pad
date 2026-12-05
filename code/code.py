# CircuitPython code for the device. Should hopefully work first try.
# There are easier to read pin defs in main.cpp as well



#type: ignore

import board, busio, analogio, rotaryio, keypad, usb_midi, displayio, terminalio
import adafruit_displayio_ssd1306
from adafruit_display_text import label
import adafruit_midi
from adafruit_midi.note_on import NoteOn
from adafruit_midi.note_off import NoteOff
from adafruit_midi.control_change import ControlChange

midi = adafruit_midi.MIDI(midi_out=usb_midi.ports[1], out_channel=0)        # setup

# OLED (SDA=GP8, SCL=GP9)
displayio.release_displays()
i2c = busio.I2C(board.GP9, board.GP8)
display = adafruit_displayio_ssd1306.SSD1306(displayio.I2CDisplay(i2c, device_address=0x3C), width=128, height=32)
screen_text = label.Label(terminalio.FONT, text="MIDI Ready", x=4, y=15)
display.root_group = displayio.Group()
display.root_group.append(screen_text)


PINS = (board.GP0, board.GP1, board.GP2, board.GP3, board.GP4, board.GP5, board.GP6, board.GP7, board.GP14, board.GP15)     # gotta be a better way of doing this
NOTES = (60, 61, 62, 63, 64, 65, 66, 67, 68, 69)
keys = keypad.Keys(PINS, value_when_pressed=False, pull=True)

# Encoders: [Encoder Object, MIDI CC, Current Value, Last Position]
encoders = [
    [rotaryio.IncrementalEncoder(board.GP10, board.GP11), 20, 64, 0],
    [rotaryio.IncrementalEncoder(board.GP12, board.GP13), 21, 64, 0],
]

# Lpots: [Analog Object, MIDI CC, Last Value]
pots = [
    [analogio.AnalogIn(board.GP26), 1, -1],
    [analogio.AnalogIn(board.GP27), 7, -1],
]

while True:
    # just like pygame
    if event := keys.events.get():
        note = NOTES[event.key_number]
        if event.pressed:
            midi.send(NoteOn(note, 127))
            screen_text.text = f"Note {note}"
        else:
            midi.send(NoteOff(note, 0))

    for enc in encoders:
        pos = enc[0].position
        if pos != enc[3]:
            enc[2] = max(0, min(127, enc[2] + (pos - enc[3]) * 2))
            enc[3] = pos
            midi.send(ControlChange(enc[1], enc[2]))
            screen_text.text = f"Enc CC{enc[1]}: {enc[2]}"

    for pot in pots:
        val = pot[0].value >> 9 # some random tutorial said to do this
        if abs(val - pot[2]) > 1:
            pot[2] = val
            midi.send(ControlChange(pot[1], val))
            screen_text.text = f"Pot CC{pot[1]}: {val}"
