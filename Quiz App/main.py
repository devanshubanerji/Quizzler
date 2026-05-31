import tkinter
from tkinter import *
from data import question_data
import random, html

random_question = {}

checked_questions = []

score = 0

def true_pressed():
    user_answer = True
    check_answer(user_answer)

def false_pressed():
    user_answer = False
    check_answer(user_answer)





def next_question():
    global random_question
    if question_data:
        random_question = random.choice(question_data)
        current_question = html.unescape((random_question["question"]))
        canvas.itemconfig(canvas_question, text=current_question)
        checked_questions.append(current_question)
        question_data.remove(random_question)
    else:
        canvas.itemconfig(canvas_question, text=f"Game Over, Your Score: {score}")
        true_button.config(state="disabled")
        false_button.config(state="disabled")




def check_answer(user_answer):
    global score
    correct_answer = random_question["correct_answer"]
    correct_answer = True if correct_answer == "True" else False
    if user_answer == correct_answer:
        score += 1
        scorecard.configure(text=f"Score: {score}")
        next_question()
    else:
        next_question()


window = tkinter.Tk()
window.title("Quizzler")
window.configure(background="RoyalBlue4", padx=20, pady=20)
scorecard = Label(window, text="Score: 0", bg="RoyalBlue4", fg="white", font=("Arial", 20, "bold"))
scorecard.grid(row=0, column=2)

true_image = PhotoImage(file="true.png")
true_button = Button(width=90, height=90,  image=true_image, bg="RoyalBlue4", highlightthickness=0, command=true_pressed)
true_button.grid(row=1, column=2)

false_image = PhotoImage(file="false.png")
false_button = Button(width=90, height=90, image=false_image, bg="RoyalBlue4", highlightthickness=0, command=false_pressed)
false_button.grid(row=2, column=2)

canvas = tkinter.Canvas(width=250, height=280)
canvas_question = canvas.create_text(125,125,text=f"Question text", width=250, fill="Black", font=("Arial", 20, "bold"))
canvas.grid(row=1, column=1,rowspan=2)

next_question()
window.mainloop()