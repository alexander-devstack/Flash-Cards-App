from textwrap import fill

import pandas as pd
from tkinter import *
import random
from pandas.core.interchange.dataframe_protocol import DataFrame

#-------------------------------CONSTANTS----------------------------------------------#
BACKGROUND_COLOR = "#B1DDC6"
current_card = {}
#--------------------------------------------PANDAS---------------------------------#
try:
    data = pd.read_csv("data/word_to_learn.csv")
except FileNotFoundError:
    original_data = pd.read_csv("data/french_words.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")


#--------------------------------------COMMANDS---------------------------------------#
def next_card():
    global  current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(to_learn)
    french_word = current_card["French"]
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_words, text=french_word, fill="black")
    canvas.itemconfig(card_background, image=canvas_image_front)
    flip_timer = window.after(ms=3000, func=flip_card)

def flip_card():
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_words, text=current_card["English"], fill="white")
    canvas.itemconfig(card_background, image=canvas_image_back)

def is_known():
    to_learn.remove(current_card)
    data = pd.DataFrame(to_learn)
    data.to_csv("data/word_to_learn.csv", index=False)
    next_card()


#------------------------------------UI------------------------------------------#

#Window
window=Tk()
window.title("Flashyyy")
window.config(bg=BACKGROUND_COLOR, pady=50, padx=50)

flip_timer = window.after(ms=3000, func=flip_card)

#Canvas
canvas_image_front=PhotoImage(file="images/card_front.png")
canvas_image_back=PhotoImage(file="images/card_back.png")
canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
card_background = canvas.create_image(400,263, image=canvas_image_front)
card_title = canvas.create_text(400, 150, text="", font=("Ariel", 40, "italic"))
card_words = canvas.create_text(400, 263, text="", font=("Ariel", 60, "bold"))
canvas.grid(column=0, row=0, columnspan=2)

#Buttons
red_cross = PhotoImage(file="images/wrong.png")
red_button = Button(image=red_cross, highlightthickness=0, command=next_card)
red_button.grid(column=0, row=1)

green_tick = PhotoImage(file="images/right.png")
green_button = Button(image=green_tick, highlightthickness=0, command=is_known)
green_button.grid(column=1, row=1)

next_card()








































window.mainloop()