from tkinter import *
from random import randint

root = Tk()
root.geometry("600x400")
root.title("Number Guessing Game")

random_number= randint(1, 100)

def guess():
    entry_value = int(num_entry.get())
    if entry_value > random_number:
        msg["text"]="Too Much! Try smaller Numbers..."
    elif entry_value < random_number:
        msg["text"]="Too Low! Try larger Numbers..."
    else:
        msg["text"] = "Congratulations! you guessed it right..."


heading = Label(root, text="Number Guessing Game", font=("Helvetica", 18 , "bold"))
heading.pack()

lb1_intro = Label(root, text="Guess a Number between 1 to 100!",font=("Helvetica", 11, "bold"))
lb1_intro.place(x=170, y=40)

lb1_number = Label(root, text="Guess Number: ")
lb1_number.place(x=10, y=110)

num_entry = Entry(root, font=("Helvetica", 30, "bold"), border=10, bg="#333", fg="white")
num_entry.place(x=100, y=90)

cal_btn= Button(root, text="Guess", width=50, height=2, bg="#333", fg="white", relief=RIDGE, command=guess)
cal_btn.place(x=140, y=160)

msg = Label(root, text="", font=("Helvetica", 12, "bold"), fg="#333")
msg.place(x=160, y=230)

root.mainloop()