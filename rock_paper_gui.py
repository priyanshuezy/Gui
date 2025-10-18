"""
Tkinter GUI for Rock Paper Scissors game.

Features:
- Buttons for Rock, Paper, Scissors, and Quit
- Shows computer choice, round result, and running score
- Uses same game logic as existing script
"""

import random
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext


def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])


def determine_winner(player, computer):
    if player == computer:
        return 'tie'
    elif (player == 'rock' and computer == 'scissors') or \
         (player == 'paper' and computer == 'rock') or \
         (player == 'scissors' and computer == 'paper'):
        return 'player'
    else:
        return 'computer'


class RockPaperScissorsApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rock Paper Scissors")
        self.resizable(False, False)
        self.configure(padx=16, pady=12)

        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.rounds = 0
        self.round_history = []
        self._create_widgets()

    def _create_widgets(self):
        title = ttk.Label(self, text="Rock Paper Scissors", font=(None, 16, 'bold'))
        title.grid(row=0, column=0, columnspan=3, pady=(0, 8))

        # Buttons
        rock_btn = ttk.Button(self, text="Rock", command=lambda: self.play('rock'))
        paper_btn = ttk.Button(self, text="Paper", command=lambda: self.play('paper'))
        scissors_btn = ttk.Button(self, text="Scissors", command=lambda: self.play('scissors'))

        rock_btn.grid(row=1, column=0, padx=6, pady=6, sticky='ew')
        paper_btn.grid(row=1, column=1, padx=6, pady=6, sticky='ew')
        scissors_btn.grid(row=1, column=2, padx=6, pady=6, sticky='ew')

        # Result display
        self.result_var = tk.StringVar(value='Make your move!')
        result_label = ttk.Label(self, textvariable=self.result_var, font=(None, 11))
        result_label.grid(row=2, column=0, columnspan=3, pady=(8, 4))

        # Computer choice
        self.computer_var = tk.StringVar(value='Computer: -')
        comp_label = ttk.Label(self, textvariable=self.computer_var)
        comp_label.grid(row=3, column=0, columnspan=3)

        # Detailed Score
        self.score_var = tk.StringVar(value='Rounds: 0 | You: 0 | Computer: 0 | Ties: 0')
        score_label = ttk.Label(self, textvariable=self.score_var, font=(None, 10, 'bold'))
        score_label.grid(row=4, column=0, columnspan=3, pady=(8, 0))

        # Stats Frame
        stats_frame = ttk.Frame(self)
        stats_frame.grid(row=5, column=0, columnspan=3, pady=(8, 0))
        
        self.stats_var = tk.StringVar(value='Win Rate: 0.0%')
        stats_label = ttk.Label(stats_frame, textvariable=self.stats_var)
        stats_label.pack()

        # Scoreboard Frame
        scoreboard_frame = ttk.LabelFrame(self, text="Game History")
        scoreboard_frame.grid(row=6, column=0, columnspan=3, pady=(8, 0), padx=4, sticky='ew')
        
        self.history_text = scrolledtext.ScrolledText(scoreboard_frame, width=30, height=6)
        self.history_text.pack(padx=4, pady=4)
        
        # Clear History button
        clear_btn = ttk.Button(scoreboard_frame, text="Clear History", command=self.clear_history)
        clear_btn.pack(pady=(0, 4))

        # Quit button
        quit_btn = ttk.Button(self, text="Quit", command=self.on_quit)
        quit_btn.grid(row=7, column=0, columnspan=3, pady=(12, 0), sticky='ew')

    def play(self, player_choice):
        computer_choice = get_computer_choice()
        self.computer_var.set(f'Computer: {computer_choice}')
        self.rounds += 1

        winner = determine_winner(player_choice, computer_choice)
        result_text = ''
        
        if winner == 'player':
            self.player_score += 1
            result_text = 'You win!'
            self.result_var.set('You win this round!')
        elif winner == 'computer':
            self.computer_score += 1
            result_text = 'Computer wins!'
            self.result_var.set('Computer wins this round!')
        else:
            self.ties += 1
            result_text = "Tie!"
            self.result_var.set("It's a tie!")

        # Update history
        round_info = f"Round {self.rounds}: You({player_choice}) vs PC({computer_choice}) - {result_text}\n"
        self.history_text.insert(tk.END, round_info)
        self.history_text.see(tk.END)
        
        win_rate = (self.player_score / self.rounds) * 100 if self.rounds > 0 else 0
        self.score_var.set(f'Rounds: {self.rounds} | You: {self.player_score} | Computer: {self.computer_score} | Ties: {self.ties}')
        self.stats_var.set(f'Win Rate: {win_rate:.1f}%')

    def clear_history(self):
        self.history_text.delete(1.0, tk.END)

    def on_quit(self):
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            self.destroy()


def main():
    app = RockPaperScissorsApp()
    app.mainloop()


if __name__ == '__main__':
    main()
