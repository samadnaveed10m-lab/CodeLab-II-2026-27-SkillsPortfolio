# Import all tkinter widgets to build the window
from tkinter import *
# messagebox gives us pop-up windows for warnings and errors
from tkinter import messagebox

# Font and colour theme (modern classic) used by every widget
FONT = 'Courier New'
BG = '#F4EFE6'
NAVY = '#1F2A44'
PANEL = '#FFFDF8'
BRASS = '#B08D57'
LIGHT_BRASS = '#D9BE8C'
BURGUNDY = '#7A1F2B'
INK = '#2B2B2B'

# Empty list that will hold one dictionary for each student
students = []

# Open studentMarks.txt and read all lines into a list
with open('studentMarks.txt') as file_handler:
    lines = file_handler.readlines()

# The first line is the number of students, so convert it to an integer
classSize = int(lines[0].strip())


# if-elif chain that turns a percentage into a grade: A (70+), B, C, D or F
def getGrade(percentage):
    if percentage >= 70:
        return 'A'
    elif percentage >= 60:
        return 'B'
    elif percentage >= 50:
        return 'C'
    elif percentage >= 40:
        return 'D'
    else:
        return 'F'


# Loop through the student lines (line 1 onwards)
for i in range(1, classSize + 1):
    # Split the line at the commas
    data = lines[i].split(',')
    # Convert the mark text into integers (strip() removes extra spaces)
    mark1 = int(data[2].strip())
    mark2 = int(data[3].strip())
    mark3 = int(data[4].strip())
    exam = int(data[5].strip())
    # Coursework = three marks added; total includes the exam; percentage is out of 160
    coursework = mark1 + mark2 + mark3
    total = coursework + exam
    percentage = total / 160 * 100
    # Store this student's details in a dictionary and add it to the list
    students.append({
        'code': data[0].strip(),
        'name': data[1].strip(),
        'marks': [mark1, mark2, mark3],
        'coursework': coursework,
        'exam': exam,
        'total': total,
        'percentage': percentage,
        'grade': getGrade(percentage),
    })


# Build the text for one student's full record
def formatRecord(s):
    text = f"Name               : {s['name']}\n"
    text += f"Student ID         : {s['code']}\n"
    text += f"Coursework marks   : {s['marks'][0]}/20, {s['marks'][1]}/20, {s['marks'][2]}/20\n"
    text += f"Coursework total   : {s['coursework']}/60\n"
    text += f"Exam mark          : {s['exam']}/100\n"
    text += f"Overall total      : {s['total']}/160\n"
    text += f"Overall percentage : {s['percentage']:.2f}%\n"
    text += f"Grade              : {s['grade']}\n"
    return text


# Update the heading, clear the text area and insert the new text
def showText(title, body):
    titleLabel.configure(text=title)
    txtarea.delete('1.0', END)
    txtarea.insert(END, body)
    # Look for an exact name or ID match first, then a partial match
