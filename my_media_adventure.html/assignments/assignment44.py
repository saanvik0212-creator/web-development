import random
import tkinter as tk

window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("300x220")
window.config(bg="lightpink")

choices = ["Rock", "Paper", "Scissors"]

result_label = tk.Label(window, text="Choose your move!", font=("Arial", 12))
result_label.pack(pady=20)

def play(user_choice):
    comp_choice = random.choice(choices)
    
    if user_choice == comp_choice:
        outcome = "It's a Tie!"
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        outcome = "You Win!"
    else:
        outcome = "Computer Wins!"
        
    result_label.config(text="You: " + user_choice + "\nComputer: " + comp_choice + "\n\n" + outcome)

# Loop to create buttons
for item in choices:
    btn = tk.Button(window, text=item, width=12, command=lambda c=item: play(c))
    btn.pack(pady=5)

window.mainloop()