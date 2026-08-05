#Author: Atharva Muley
#Date: 22/06/2026
#Purpose: Maths Game

from tkinter import *
import tkinter as tk
from tkinter import messagebox
import os
import random

current_user = None

quiz_questions = {
    "Easy": [{
            "question": "What is 2 + 2?",
            "options": ["3", "4", "5", "6"],
            "answer": "4"
        },
        {
            "question": "What is 10 - 3?",
            "options": ["5", "6", "7", "8"],
            "answer": "7"
        }],
    "Medium": [{
            "question": "What is 12 x 12?",
            "options": ["124", "144", "132", "156"],
            "answer": "144"
        }],
    "Hard": [{
            "question": "What is 15 x 23?",
            "options": ["345", "355", "335", "365"],
            "answer": "345"
        }]
}


def main_menu():
    clear_screen()
    title = Label(main_screen, text="Welcome to Math Mania!", font=("Courier New", 35, "bold"))
    title.pack()

    login_button = Button(main_screen, text="Login", command=login_screen, font=("Comic Sans MS", 10), width=20, height=3)
    login_button.pack()

    signup_button = Button(main_screen, text="Signup", command=signup_screen, font=("Comic Sans MS", 10), width=20, height=3)
    signup_button.pack()

    close_button = Button(main_screen, text="Exit", command=close_program)
    close_button.pack()

def signup_screen():
    clear_screen()

    global username_entry, password_entry, con_password_entry

    title = Label(main_screen, text="Sign Up", font = ("Comic Sans MS", 20))
    title.pack()

    username_label = Label(main_screen, text="Enter desired username", font = ("Comic Sans MS", 10))
    username_label.pack()
    username_entry = Entry(main_screen)
    username_entry.pack()

    password_label = Label(main_screen, text="Create a new password", font = ("Comic Sans MS", 10))
    password_label.pack()
    password_entry = Entry(main_screen)
    password_entry.pack()

    con_password_label = Label(main_screen, text="Confirm password", font = ("Comic Sans MS", 10))
    con_password_label.pack()
    con_password_entry = Entry(main_screen)
    con_password_entry.pack()

    sign_up_but = Button(main_screen, text="Sign Up", command=signup, font=("Comic Sans MS", 10))
    sign_up_but.pack()

    back_but = Button(main_screen, text="Back", command=main_menu, font = ("Comic Sans MS", 10))
    back_but.pack()

def signup():
    username=username_entry.get()
    password = password_entry.get()
    con_password = con_password_entry.get()

    if username == "" or password == "" or con_password == "":
        messagebox.showerror("Error", "Please fill all fields")
        return
    
    if password != con_password:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    #filepath = r"C:\Users\xxath\Downloads\users.txt"
    filepath = os.path.join(os.path.dirname(__file__), "users.txt")

    try:
        with open(filepath, "r") as file:
            for line in file:
                stored_user, stored_pass = line.strip().split(",")
                if stored_user == username:
                    messagebox.showerror("Error", "Username already exists")
                    return
    except FileNotFoundError:
        pass

    with open(filepath, "a") as file:
        file.write(f"{username},{password}\n")

    messagebox.showinfo("Success", "Account created!")
    
    main_menu()

def login_screen():
    clear_screen()

    global login_username, login_password

    title = Label(main_screen, text="Login", font = ("Comic Sans MS", 20))
    title.pack()

    username_label = Label(main_screen, text="Enter username", font = ("Comic Sans MS", 10))
    username_label.pack()
    login_username = Entry(main_screen)
    login_username.pack()

    password_label = Label(main_screen, text="Enter password", font = ("Comic Sans MS", 10))
    password_label.pack()
    login_password = Entry(main_screen)
    login_password.pack()

    login_but = Button(main_screen, text="Login", command=login, font=("Comic Sans MS", 10))
    login_but.pack()

    back_but = Button(main_screen, text="Back", command=main_menu, font = ("Comic Sans MS", 10))
    back_but.pack()

def login():
    global current_user
    username = login_username.get()
    password = login_password.get()

    filepath = os.path.join(os.path.dirname(__file__), "users.txt")

    try:
        with open(filepath, "r") as file:
            for line in file:
                stored_user, stored_pass = line.strip().split(",")

                if username == stored_user and password == stored_pass:
                    current_user = username
                    messagebox.showinfo("Success", "Login successful!")
                    choose_difficulty()
                    return

        messagebox.showerror("Error", "Invalid username or password")

    except FileNotFoundError:
        messagebox.showerror("Error", "No users registered")


def choose_difficulty():
    clear_screen()

    difficulty_names = ["Easy", "Medium", "Hard"]

    title = Label(main_screen, text="Choose Difficulty", font=("Comic Sans MS", 20))
    title.pack(pady=(30, 5))

    subtitle = Label(main_screen, text="Drag the slider to pick your level", font=("Comic Sans MS", 10))
    subtitle.pack()

    difficulty_label = Label(main_screen, text="Easy", font=("Courier New", 28, "bold"))
    difficulty_label.pack(pady=(20, 2))

    def show_difficulty(value):
        i = int(float(value))
        difficulty_label.config(text=difficulty_names[i])
        play_btn.config(text=f"Play on {difficulty_names[i]}")

    slider = Scale(
        main_screen,
        from_=0, to=2,
        orient=HORIZONTAL,
        showvalue=False,
        command=show_difficulty,
        length=250
    )
    slider.pack()
    slider.set(0)

    below_slider_frame = Frame(main_screen)
    below_slider_frame.pack()
    Label(below_slider_frame, text="Easy", font=("Comic Sans MS", 9)).pack(side=LEFT, padx=28)
    Label(below_slider_frame, text="Medium", font=("Comic Sans MS", 9)).pack(side=LEFT, padx=28)
    Label(below_slider_frame, text="Hard", font=("Comic Sans MS", 9)).pack(side=LEFT, padx=28)

    play_btn = Button(main_screen, text="Play on Easy",
                    command=lambda: start_quiz(difficulty_names[int(slider.get())], current_user),
                    font=("Comic Sans MS", 10), width=20, height=2)
    play_btn.pack(pady=(30, 5))

    leaderboard_btn = Button(main_screen, text="Leaderboard", font=("Comic Sans MS", 10), width=20, height=2)
    leaderboard_btn.pack(pady=5)

    logout_btn = Button(main_screen, text="Log Out", command=main_menu, font=("Comic Sans MS", 10), width=20, height=2)
    logout_btn.pack(pady=5)

    close_button = Button(main_screen, text="Exit", command=close_program, font=("Comic Sans MS", 10))
    close_button.pack(pady=(5, 20)) 


class Quiz:
    def __init__(self, screen, difficulty, username):
        self.screen = screen
        self.difficulty = difficulty
        self.username = username
        self.score = 0
        self.question_no = 0
        self.questions = quiz_questions[difficulty]
        self.selected = StringVar()
        self.show_question()

    def show_question(self):
        clear_screen()

        q = self.questions[self.question_no]

        Label(self.screen, text=f"Score: {self.score}", font=("Comic Sans MS", 12)).pack(pady=10)
        Label(self.screen, text=f"Question {self.question_no + 1} of {len(self.questions)}", font=("Comic Sans MS", 10))
        Label(self.screen, text=q["question"], font=("Courier New", 18, "bold")).pack(pady=30)

        self.selected.set(None)
        for option in q["options"]:
            Radiobutton(self.screen, text=option, variable=self.selected, value=option, font=("Comic Sans MS", 11)).pack()

        Button(self.screen, text="Submit", font=("Comic Sans MS", 10), width=15, height=2, command=self.submit).pack(pady=20)

    def submit(self):
        if self.selected.get() == "":
            messagebox.showwarning("No option chosen!", "Please select an answer!")
            return

        if self.selected.get() == self.questions[self.question_no]["answer"]:
            self.score += 1

        self.question_no += 1

        if self.question_no >= len(self.questions):
            self.end()
        else:
            self.show_question()

    def end(self):
        clear_screen()

        Label(self.screen, text="Quiz Complete!", font=("Courier New", 28, "bold")).pack(pady=60)
        Label(self.screen, text=f"{self.username} scored {self.score} / {len(self.questions)}", font=("Comic Sans MS", 14)).pack()
        Button(self.screen, text="Main Menu", font=("Comic Sans MS", 10), width=15, height=2, command=main_menu).pack(pady=20)
        

def start_quiz(difficulty, username):
    Quiz(main_screen, difficulty, username)

def clear_screen():
    for widget in main_screen.winfo_children():
        widget.destroy()

def close_program():
    if messagebox.askyesno("Exit", "Are you sure you want to quit?"):
        main_screen.destroy()

main_screen = Tk()
main_screen.geometry("800x600")
main_screen.title("Welcome Screen")

main_menu()
main_screen.mainloop()
