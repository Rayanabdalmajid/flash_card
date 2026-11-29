from hmac import new
from tkinter import *
import pandas
from random import choice
BACKGROUND_COLOR = "#B1DDC6"
# a dict for each card cause it has two keys and to_learn is a list of dict
current_card = {}

try:
    data = pandas.read_csv("data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("data/german_words - Sheet1.csv")
    to_learn = original_data.to_dict(orient="records")
else:
    to_learn = data.to_dict(orient="records")



# generate new word
def next_card():
    global timer, current_card, data
    # so that the timer count will start after I land on  a card and wait 3 sec, no when shuffling
    window.after_cancel(timer)
    current_card = choice(to_learn)
    canvas.itemconfig(word, text= current_card["German"], fill="black")
    canvas.itemconfig(title, text="German", fill="black")
    canvas.itemconfig(canvas_background, image= front_of_card_image)
    timer = window.after(3000, func=flip_card)

def is_known():
    to_learn.remove(current_card)
    df = pandas.DataFrame(to_learn)
    df.to_csv("data/words_to_learn.csv", index=False)
    next_card()

def flip_card():
    canvas.itemconfig(title, fill="white", text="English")
    canvas.itemconfig(word, fill="white", text=current_card["English"])
    # here we don't create new canvas image, we just change the image of the one we already created
    canvas.itemconfig(canvas_background, image= back_of_card_image)


# UI
window = Tk()
window.title("flashy")
window.config(pady=50, padx=50,bg= BACKGROUND_COLOR)
timer = window.after(3000, func=flip_card)

front_of_card_image = PhotoImage(file="images/card_front.png")
back_of_card_image = PhotoImage(file="images/card_back.png")
canvas = Canvas(height=526, width=800, bg=BACKGROUND_COLOR, highlightthickness=0)
canvas_background = canvas.create_image(405, 270, image=front_of_card_image)
canvas.grid(row=0, column=0, columnspan=2)
title = canvas.create_text(400, 150, text="Title", font=("Arial", 40, "italic"))
word = canvas.create_text(400, 263, text="Word", font=("Arial", 60, "bold"))

right_image = PhotoImage(file= "images/right.png")
known_button = Button(image=right_image, highlightthickness=0,borderwidth=0, command=is_known)
known_button.grid(column=1, row=1)

wrong_image = PhotoImage(file= "images/wrong.png")
unknown_button = Button(image=wrong_image, highlightthickness=0, borderwidth=0, command=next_card)
unknown_button.grid(column=0, row=1)


next_card()




window.mainloop()
