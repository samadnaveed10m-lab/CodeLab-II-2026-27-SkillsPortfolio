# Import all tkinter widgets (Tk, Frame, Label, Button)
from tkinter import *
# messagebox gives us pop-up windows for warnings and errors
from tkinter import messagebox
# random lets Alexa pick a joke by chance
import random

# Font and colour theme (modern classic) used by every widget
FONT = 'Courier New'
BG = '#F4EFE6'
CARD = '#FFFDF8'
NAVY = '#1F2A44'
BURGUNDY = '#7A1F2B'
BRASS = '#B08D57'
INK = '#2B2B2B'

# Two empty lists: one for the setups and one for the punchlines
setups = []
punchlines = []
# Remembers which joke is on screen (-1 means no joke yet)
current = {'index': -1}

# Open the jokes file with 'with' so it closes automatically, then read every line into a list
with open('randomJokes.txt') as file_handler:
    lines = file_handler.readlines()

# Go through each line of the file
for line in lines:
    # Only use lines that contain a question mark (setup + punchline)
    if '?' in line:
        # Split at the first '?' to separate the setup from the punchline
        data = line.split('?', 1)
        # Put the '?' back on the setup and remove the hidden newline from the punchline with rstrip()
        setups.append(data[0] + '?')
        punchlines.append(data[1].rstrip())