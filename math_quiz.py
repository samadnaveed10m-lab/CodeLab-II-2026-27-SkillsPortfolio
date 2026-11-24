# Import Tkinter widgets and messagebox for GUI and pop-up messages
from tkinter import *
from tkinter import messagebox
# Import random module for generating random numbers and choose math operations
import random

# Define monospace font family used across all UI elements 
FONT = 'Courier New'
# Define warn vintage color palette consisting of background, panel, navy, burgundy, brass, ink, green, and red colors
BG = '#F4EFE6'
PANEL = '#E8DFCC'
NAVY = '#1F2A44'
BURGUNDY = '#7A1F2B'
BRASS = '#8A6A2F'
INK = '#2B2B2B'
GREEN = '#2F6B4F'
RED = '#9B1C2C'

# Set the total number of quations per quiz round
TOTAL_QUESTIONS = 10
# Map numeric difficulty levels (1-3) to readable labels (Easy, Moderate, Advanced) for display in the UI
levelNames = ['Easy', 'Moderate', 'Advanced']
# Central dictionary storing active quiz state, score, progress, and current problems
game = {'level': 1, 'score': 0, 'question': 0, 'attempt': 1,
        'num1': 0, 'num2': 0, 'operation': '+'}


# Bring the target frame to the front of the window stack
def switchToFrame(frame):
    frame.tkraise()

# Factory helper to create consistently stylyed flat buttons with hover feedback
def styledButton(parent, text, command, bg=NAVY, width=30):
    return Button(parent, text=text, command=command, bg=bg, fg=BG,
                  activebackground=BURGUNDY, activeforeground=BG,
                  font=(FONT, 12, 'bold'), relief=FLAT, width=width,
                  pady=8, cursor='hand2')


# generate a random integer scaled by difficulty: 1-digit, 2-digit, or 4-digit
def displayMenu():
    game['score'] = 0
    game['question'] = 0
    switchToFrame(menuFrame)