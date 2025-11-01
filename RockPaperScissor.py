from tkinter import *
import random

root = Tk()
root.title("Rock Paper Scissor")
root.geometry("700x500")
root.resizable(False, False)
# --------> Vriables <--------
user_score = 0
comp_score = 0
tie = 0

# --------> Creating Function <--------
def player_choice(button):
    global user_score, comp_score, tie

    user_choice = button['text']
    comp_choice = random.choice(["Rock", "Paper", "Scissor"])

    if user_choice == comp_choice:
        result = "It's a tie!"
        tie+=1
    elif(user_choice=="Rock" and comp_choice=="Scissor" or user_choice=="Paper" and comp_choice=="Rock" or user_choice=="Scissor" and comp_choice=="Paper"):
        result= "Congratulations! You Won..."
        user_score+=1
    else:
        result="Ah... Computer Won!"
        comp_score+=1        
    
    my_result_label.config(text=result)
    user_score1.config(text=str(user_score))
    comp_score1.config(text=str(comp_score))
    user_choice1.config(text=button['text'])
    comp_choice1.config(text=comp_choice)


# --------> Creating Label <--------
my_Title = Label(text="Rock Paper Scissors", font=("Helvatica", 25, "bold"), fg="#333")
my_Title.pack()

my_label1 = Label(text="Your Options: ", font=("Helvatica", 15, "bold"), fg="#333")
my_label1.place(x=70, y=130)

my_label2 = Label(text="Score: ", font=("Helvatica", 15, "bold"), fg="#333")
my_label2.place(x=70, y=250)

#--------> Result Label <--------
my_result_label = Label(text="", font=("Helvetica", 12, "bold"), fg="green")
my_result_label.place(x=250, y=80) 

# --------> Result of Score <--------
user_score_label = Label(text="Your Score: ", font=("Helvatica", 11, "bold"), fg="#333")
user_score_label.place(x=90, y=300)

user_score1 = Label(text="", font=("Helvatica", 11, "bold"), fg="#333")
user_score1.place(x=205, y=300)

comp_score_label = Label(text="Computer Score: ", font=("Helvatica", 11, "bold"), fg="#333")
comp_score_label.place(x=350, y=300)

comp_score1 = Label(text="", font=("Helvatica", 11, "bold"), fg="#333")
comp_score1.place(x=500, y=300)

# --------> User and computer choice <--------
user_choice_label= Label(text="Your Choice: ", font=("Helvatica", 11, "bold"), fg="#333")
user_choice_label.place(x=90, y=370)

user_choice1= Label(text="", font=("Helvatica", 11, "bold"), fg="#333")
user_choice1.place(x=205, y=370)

comp_choice_label= Label(text="Computer Choice: ", font=("Helvatica", 11, "bold"), fg="#333")
comp_choice_label.place(x=350, y=370)

comp_choice1= Label(text="", font=("Helvatica", 11, "bold"), fg="#333")
comp_choice1.place(x=500, y=370)



# --------> Creating Buttons <--------
b1 = Button(root, text="Rock", font=("Helvatica", 18, "bold"), bg="#CBC3E3", command=lambda: player_choice(b1))
b2 = Button(root, text="Paper", font=("Helvatica", 18, "bold"), bg="#CBC3E3", command=lambda: player_choice(b2))
b3 = Button(root, text="Scissor", font=("Helvatica", 18, "bold"), bg="#CBC3E3", command=lambda: player_choice(b3))

b1.place(x=200, y=170)
b2.place(x=300, y=170)
b3.place(x=400, y=170)


root.mainloop()