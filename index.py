import tkinter as tk
import random

# Game Variables
player_score = 0
computer_score = 0
balls = 0
innings = 1
player_batting = True
game_over = False

# Toss Function
def toss(choice):
    global player_batting
    toss_result = random.choice(["Heads", "Tails"])

    if choice == toss_result:
        status_label.config(text=f"You won the toss! Choose Bat or Bowl.")
        toss_frame.pack_forget()
        decision_frame.pack(pady=10)
    else:
        player_batting = random.choice([True, False])
        status_label.config(text=f"You lost the toss! Computer chooses.")
        toss_frame.pack_forget()
        start_game()

# Choose Bat or Bowl
def choose(option):
    global player_batting
    player_batting = True if option == "Bat" else False
    decision_frame.pack_forget()
    start_game()

# Start Game
def start_game():
    update_scoreboard()
    buttons_frame.pack(pady=10)
    status_label.config(text="Match Started!")

# Handle Bat/Bowl
def play(user_choice):
    global player_score, computer_score, balls, innings, player_batting, game_over

    if game_over:
        return

    computer_choice = random.randint(1, 6)
    result_label.config(text=f"Computer chose: {computer_choice}")

    if player_batting:
        if user_choice == computer_choice:
            status_label.config(text="You are OUT!")
            switch_innings()
        else:
            player_score += user_choice
    else:
        if user_choice == computer_choice:
            status_label.config(text="Computer is OUT!")
            switch_innings()
        else:
            computer_score += computer_choice

    balls += 1
    update_scoreboard()

    if balls >= 6:
        switch_innings()

# Switch Innings
def switch_innings():
    global innings, balls, player_batting

    balls = 0

    if innings == 1:
        innings = 2
        player_batting = not player_batting
        status_label.config(text="Second Innings Started!")
    else:
        end_game()

# Update Scoreboard
def update_scoreboard():
    score_label.config(
        text=f"Your Score: {player_score} | Computer: {computer_score} | Balls: {balls}/6"
    )

# End Game
def end_game():
    global game_over
    game_over = True

    if player_score > computer_score:
        status_label.config(text="🎉 You Win!")
    elif player_score < computer_score:
        status_label.config(text="💻 Computer Wins!")
    else:
        status_label.config(text="🤝 It's a Tie!")

# Restart Game
def restart():
    global player_score, computer_score, balls, innings, player_batting, game_over

    player_score = 0
    computer_score = 0
    balls = 0
    innings = 1
    player_batting = True
    game_over = False

    score_label.config(text="")
    result_label.config(text="")
    status_label.config(text="Choose Heads or Tails for Toss")
    buttons_frame.pack_forget()
    decision_frame.pack_forget()
    toss_frame.pack(pady=10)

# GUI Setup
root = tk.Tk()
root.title("🏏 Full Cricket Game")
root.geometry("500x500")
root.configure(bg="#e6f2ff")

title = tk.Label(root, text="🏏 Cricket Match (1 Over)", font=("Arial", 20, "bold"), bg="#e6f2ff")
title.pack(pady=10)

status_label = tk.Label(root, text="Choose Heads or Tails for Toss", font=("Arial", 14), bg="#e6f2ff")
status_label.pack(pady=5)

score_label = tk.Label(root, text="", font=("Arial", 14), bg="#e6f2ff")
score_label.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12), bg="#e6f2ff")
result_label.pack(pady=5)

# Toss Buttons
toss_frame = tk.Frame(root, bg="#e6f2ff")
toss_frame.pack(pady=10)

tk.Button(toss_frame, text="Heads", command=lambda: toss("Heads")).pack(side="left", padx=10)
tk.Button(toss_frame, text="Tails", command=lambda: toss("Tails")).pack(side="left", padx=10)

# Bat/Bowl Decision
decision_frame = tk.Frame(root, bg="#e6f2ff")

tk.Button(decision_frame, text="Bat", width=10, command=lambda: choose("Bat")).pack(side="left", padx=10)
tk.Button(decision_frame, text="Bowl", width=10, command=lambda: choose("Bowl")).pack(side="left", padx=10)

# Run Buttons
buttons_frame = tk.Frame(root, bg="#e6f2ff")

for run in [1, 2, 3, 4, 5, 6]:
    tk.Button(buttons_frame, text=str(run), width=5, height=2,
              command=lambda r=run: play(r)).pack(side="left", padx=5)

# Restart Button
tk.Button(root, text="Restart Match", bg="green", fg="white", command=restart).pack(pady=20)

root.mainloop()
