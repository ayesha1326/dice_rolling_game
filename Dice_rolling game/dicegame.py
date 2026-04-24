import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random
import json
from datetime import datetime

class DiceGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎲 Advanced Dice Rolling Game")
        self.root.geometry("650x500")

       
        self.roll_count = 0
        self.player_score = 0
        self.computer_score = 0
        self.dark_mode = True

      
        self.dark_bg = "#1e1e2f"
        self.light_bg = "#f2f2f2"
        self.dark_fg = "white"
        self.light_fg = "black"

        self.set_theme()

       
        self.title = tk.Label(root, text="🎲 Dice Rolling Game 🎲",
                              font=("Arial", 20, "bold"),
                              bg=self.bg, fg=self.fg)
        self.title.pack(pady=10)

        
        self.mode = tk.StringVar(value="Player vs Computer")

        tk.OptionMenu(root, self.mode,
                      "Player vs Computer",
                      "Solo Mode").pack()

       
        tk.Label(root, text="Number of Dice:",
                 bg=self.bg, fg=self.fg).pack()

        self.entry = tk.Entry(root, font=("Arial", 12))
        self.entry.insert(0, "2")
        self.entry.pack(pady=5)

        
        tk.Button(root, text="🎲 Roll Dice",
                  command=self.roll_dice,
                  bg="green", fg="white",
                  font=("Arial", 12, "bold")).pack(pady=5)

        tk.Button(root, text="🌗 Toggle Theme",
                  command=self.toggle_theme).pack(pady=5)

        tk.Button(root, text="📁 Save History",
                  command=self.save_history).pack(pady=5)

        
        self.result_label = tk.Label(root, text="Result will appear here",
                                     font=("Arial", 12),
                                     bg=self.bg, fg="yellow")
        self.result_label.pack(pady=10)

       
        self.score_label = tk.Label(root, text="Score: 0 - 0",
                                    font=("Arial", 12),
                                    bg=self.bg, fg=self.fg)
        self.score_label.pack(pady=5)

        
        self.frame = tk.Frame(root, bg=self.bg)
        self.frame.pack()

        
        self.dice_images = []
        for i in range(1, 7):
            img = Image.open(f"dice{i}.png").resize((60, 60))
            self.dice_images.append(ImageTk.PhotoImage(img))

   
    def set_theme(self):
        if self.dark_mode:
            self.bg = self.dark_bg
            self.fg = self.dark_fg
        else:
            self.bg = self.light_bg
            self.fg = self.light_fg

        self.root.configure(bg=self.bg)

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.set_theme()
        self.title.config(bg=self.bg, fg=self.fg)
        self.score_label.config(bg=self.bg, fg=self.fg)
        self.result_label.config(bg=self.bg, fg=self.fg)

    
    def animate_roll(self):
        for _ in range(8):
            for widget in self.frame.winfo_children():
                widget.destroy()

            temp = random.randint(1, 6)
            lbl = tk.Label(self.frame, image=self.dice_images[temp-1], bg=self.bg)
            lbl.pack(side="left")

            self.root.update()
            self.root.after(100)

    def roll_dice(self):
        try:
            num = int(self.entry.get())
            if num <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Enter valid number")
            return

        self.animate_roll()

        player = []
        computer = []

        
        for _ in range(num):
            player.append(random.randint(1, 6))

        
        if self.mode.get() == "Player vs Computer":
            for _ in range(num):
                computer.append(random.randint(1, 6))

            p_total = sum(player)
            c_total = sum(computer)

            if p_total > c_total:
                result = "🏆 Player Wins!"
                self.player_score += 1
            elif c_total > p_total:
                result = "🤖 Computer Wins!"
                self.computer_score += 1
            else:
                result = "🤝 Draw!"

            self.score_label.config(
                text=f"Score: {self.player_score} - {self.computer_score}"
            )

            self.result_label.config(
                text=f"{result}\nPlayer: {p_total} | Computer: {c_total}"
            )

            self.save_log(p_total, c_total, result)

        else:
            self.result_label.config(
                text=f"Total: {sum(player)}"
            )

    
    def save_log(self, p, c, result):
        data = {
            "time": str(datetime.now()),
            "player": p,
            "computer": c,
            "result": result
        }

        try:
            with open("history.json", "r") as f:
                logs = json.load(f)
        except:
            logs = []

        logs.append(data)

        with open("history.json", "w") as f:
            json.dump(logs, f, indent=4)

    def save_history(self):
        messagebox.showinfo("Saved", "Game history saved successfully!")



root = tk.Tk()
app = DiceGame(root)
root.mainloop()