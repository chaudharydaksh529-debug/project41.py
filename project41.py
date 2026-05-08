from tkinter import *
from tkinter import ttk
import random

root = Tk()
root.title("Rock Paper Scissors")
root.geometry("400x300")
root.configure(bg="#83a5bf")

options = ["rock", "paper", "scissors"]

result_label = Label(root, text="", font=("Arial", 14), bg="#83a5bf")
result_label.pack(pady=20)

def user_choice(choice):
    computer_choice = random.choice(options)

    if choice == computer_choice:
        result = "It is a tie!"
    
    elif (
        (choice == "rock" and computer_choice == "scissors") or
        (choice == "paper" and computer_choice == "rock") or
        (choice == "scissors" and computer_choice == "paper")
    ):
        result = f"{choice} beats {computer_choice}, You Win!"
    
    else:
        result = f"{computer_choice} beats {choice}, Computer Wins!"

    result_label.config(
        text=f"You chose: {choice}\nComputer chose: {computer_choice}\n\n{result}"
    )

def play():
    rock_button = ttk.Button(root, text="Rock",
                             command=lambda: user_choice("rock"))

    paper_button = ttk.Button(root, text="Paper",
                              command=lambda: user_choice("paper"))

    scissors_button = ttk.Button(root, text="Scissors",
                                 command=lambda: user_choice("scissors"))

    rock_button.pack(pady=5)
    paper_button.pack(pady=5)
    scissors_button.pack(pady=5)

play()

root.mainloop()