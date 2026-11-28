# Import all tkinter widgets (Tk, Frame, Label, Button, Entry)
from tkinter import *
# messagebox gives us pop-up windows for answers and errors
from tkinter import messagebox
# random is needed for the random numbers and the random + or - sign
import random

# Font and colour theme (modern classic) used by every widget
FONT = 'Courier New'
BG = '#F4EFE6'
PANEL = '#E8DFCC'
NAVY = '#1F2A44'
BURGUNDY = '#7A1F2B'
INK = '#2B2B2B'
GREEN = '#2F6B4F'
RED = '#9B1C2C'

# Each game has 10 questions
TOTAL_QUESTIONS = 10
levelNames = ['Easy', 'Moderate', 'Advanced']
# Dictionary that stores the game state, so functions can change it without 'global'
game = {'level': 1, 'score': 0, 'question': 0, 'attempt': 1,
        'num1': 0, 'num2': 0, 'operation': '+'}


# Bring the chosen frame to the front (frame switching with tkraise)
def switchToFrame(frame):
    frame.tkraise()


# Helper that creates a button with the same colours and font every time
def styledButton(parent, text, command, bg=NAVY, width=30):
    return Button(parent, text=text, command=command, bg=bg, fg=BG,
                  activebackground=BURGUNDY, activeforeground=BG,
                  font=(FONT, 12, 'bold'), relief=FLAT, width=width,
                  pady=8, cursor='hand2')


# Reset the score and question number, then show the difficulty menu
def displayMenu():
    game['score'] = 0
    game['question'] = 0
    switchToFrame(menuFrame)


# Return a random number for the level: 1 digit, 2 digits or 4 digits
def randomInt(level):
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


# Randomly choose addition (+) or subtraction (-)
def decideOperation():
    if random.randint(1, 2) == 1:
        return '+'
    else:
        return '-'


# Work out the correct answer for the problem
def getAnswer(num1, num2, operation):
    if operation == '+':
        return num1 + num2
    else:
        return num1 - num2


# Show the problem and the question number on the screen
def displayProblem(question, num1, num2, operation):
    problemLabel.configure(text=f'{num1} {operation} {num2} =')
    progressLabel.configure(text=f'Question {question} of {TOTAL_QUESTIONS}')


# Compare the typed answer with the correct answer (True or False)
def isCorrect(answer, num1, num2, operation):
    return answer == getAnswer(num1, num2, operation)