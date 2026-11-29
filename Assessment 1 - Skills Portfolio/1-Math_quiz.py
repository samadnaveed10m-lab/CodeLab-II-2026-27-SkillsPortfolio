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

# Turn the score out of 100 into a grade and a short message
def getGrade(score):
    if score >= 90:
        return 'A+', 'Outstanding work!'
    elif score >= 80:
        return 'A', 'Excellent!'
    elif score >= 70:
        return 'B', 'Great job!'
    elif score >= 60:
        return 'C', 'Good effort.'
    elif score >= 50:
        return 'D', 'Keep practising.'
    else:
        return 'F', "Don't give up, try again!"


# Show the final score and grade, then ask the user to play again
def displayResults(score):
    grade, message = getGrade(score)
    scoreResult.configure(text=f'Your score: {score} / 100')
    gradeResult.configure(text=f'Grade: {grade}')
    messageResult.configure(text=message)
    switchToFrame(resultsFrame)
    root.update()
    answer = messagebox.askyesno('Play Again', 'Would you like to play again?')
    if answer:
        displayMenu()
    else:
        root.destroy()


# Create a new random problem and clear the answer box
def nextQuestion():
    game['question'] += 1
    game['attempt'] = 1
    num1 = randomInt(game['level'])
    num2 = randomInt(game['level'])
    operation = decideOperation()
    # Swap the numbers so subtraction never gives a negative answer
    if operation == '-' and num1 < num2:
        num1, num2 = num2, num1
    game['num1'] = num1
    game['num2'] = num2
    game['operation'] = operation
    displayProblem(game['question'], num1, num2, operation)
    answerEntry.delete(0, END)
    feedbackLabel.configure(text='')
    answerEntry.focus()


# Save the chosen level, reset the score and start the first question
def startQuiz(level):
    game['level'] = level
    game['score'] = 0
    game['question'] = 0
    levelLabel.configure(text=f'{levelNames[level - 1]} level')
    scoreLabel.configure(text='Score: 0')
    switchToFrame(quizFrame)
    nextQuestion()


# After each question: show the results after question 10, otherwise ask the next one
def goToNext():
    if game['question'] >= TOTAL_QUESTIONS:
        displayResults(game['score'])
    else:
        nextQuestion()


# Check the typed answer: 10 points on the first try, 5 points on the second try
def checkAnswer():
    text = answerEntry.get().strip()
    if not text.isdigit():
        messagebox.showerror('Error', 'Please enter a whole number.')
        return
    answer = int(text)
    num1 = game['num1']
    num2 = game['num2']
    operation = game['operation']
    if isCorrect(answer, num1, num2, operation):
        # 10 points for the first attempt, 5 points for the second
        if game['attempt'] == 1:
            points = 10
        else:
            points = 5
        game['score'] += points
        scoreLabel.configure(text=f"Score: {game['score']}")
        messagebox.showinfo('Correct', f'Correct! You earned {points} points.')
        goToNext()
    # Wrong on the first try: give the user a second chance
    elif game['attempt'] == 1:
        game['attempt'] = 2
        answerEntry.delete(0, END)
        feedbackLabel.configure(text='Wrong! Try again for 5 points.')
    else:
        # Wrong on the second try: show the correct answer and move on
        correct = getAnswer(num1, num2, operation)
        messagebox.showerror('Wrong', f'The correct answer is {correct}.')
        goToNext()


# Lets the user press the Enter key instead of clicking Submit
def onEnter(event):
    checkAnswer()