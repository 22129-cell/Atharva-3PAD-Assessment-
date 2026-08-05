# Author: Atharva Muley
# Date: 22/06/2026
# Purpose: Maths Game

# Importing tkinter library and other important components from tkinter and python.
from tkinter import *
import tkinter as tk
from tkinter import messagebox
import os
import random

# Setting global variable current_user to None for use later on.
current_user = None

# Creating a dictionary of quiz questions with a sub list of question, options and answers for each difficulty.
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

# Creating the start up screen with login and sign up buttons.
def startup_screen():
    clear_screen()
    title = Label(main_screen, text="Welcome to Math Mania!", font=("Courier New", 35, "bold"))
    title.pack()

    login_button = Button(main_screen, text="Login", command=login_screen, font=("Comic Sans MS", 10), width=20, height=3)
    login_button.pack()

    signup_button = Button(main_screen, text="Signup", command=signup_screen, font=("Comic Sans MS", 10), width=20, height=3)
    signup_button.pack()

    close_button = Button(main_screen, text="Exit", command=close_program)
    close_button.pack()

# Signup screen function diplays signup entry boxes allowing user to create a new account.
# This is called when user presses sign up button on start up screen.
def signup_screen():
    clear_screen()

    # Global variable for all the entry fields so they can be accessed from the sign up function.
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

    sign_up_but = Button(main_screen, text="Sign Up", command=create_account, font=("Comic Sans MS", 10))
    sign_up_but.pack()

    back_but = Button(main_screen, text="Back", command=startup_screen, font = ("Comic Sans MS", 10))
    back_but.pack()

# Function checks fields on signup screen and creates the account.
def create_account():
    # Accessing all the blobal variable of the signup screen fields from above.
    username=username_entry.get()
    password = password_entry.get()
    con_password = con_password_entry.get()

    # Validating if fields are empty, or if passwords don't match it will shows a message box error.

    if username == "" or password == "" or con_password == "":
        messagebox.showerror("Error", "Please fill all fields")
        return
    
    if password != con_password:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    # Setting a filepath for the account details text file to be placed.
    # The file path will create the file in the same folder that the code is in.
    filepath = os.path.join(os.path.dirname(__file__), "users.txt")

    # Using a try and except code block allows the code to try and open the file if it exists and if not it will pass the error and continue the code.
    try:
        with open(filepath, "r") as file:
            # This for loop goes through every line in the file and splits the username and password with a comma and stores them into their respective variables.
            for line in file:
                stored_user, stored_pass = line.strip().split(",")
                # Checking if username already exists in the file.
                if stored_user == username:
                    messagebox.showerror("Error", "Username already exists")
                    return
    except FileNotFoundError:
        pass

    # Once everything is validated this block will append the account details to the user.txt file to store.
    with open(filepath, "a") as file:
        file.write(f"{username},{password}\n")

    messagebox.showinfo("Success", "Account created!")
    
    startup_screen()

# Login screen function displays entry fields and buttons for the login screen.
def login_screen():
    clear_screen()

    # Defining blobal variables for login entry fields so that they can be accesses from the login function below.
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

    back_but = Button(main_screen, text="Back", command=startup_screen, font = ("Comic Sans MS", 10))
    back_but.pack()

# Login function checks if username and password match the user.txt file and then continues to the choose difficulty screen.
def login():
    # Define global variable for current_user and assign it the value of username only if it is a valid username.
    # This allows me to use the variable in the quiz class to and also for the leaderboard in the future.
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

# Choose diificulty functions displays the difficulty screen with difficulty slider, leaderboard and exit buttons.
def choose_difficulty():
    clear_screen()

    difficulty_names = ["Easy", "Medium", "Hard"]

    title = Label(main_screen, text="Choose Difficulty", font=("Comic Sans MS", 20))
    title.pack(pady=(30, 5))

    subtitle = Label(main_screen, text="Drag the slider to pick your level", font=("Comic Sans MS", 10))
    subtitle.pack()

    difficulty_label = Label(main_screen, text="Easy", font=("Courier New", 28, "bold"))
    difficulty_label.pack(pady=(20, 2))

    # Changes the difficulty label and play button in real time based on the slider for more dynamic user interface.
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

    # Labels for easy medium and hard jsut below the slider.
    below_slider_frame = Frame(main_screen)
    below_slider_frame.pack()
    Label(below_slider_frame, text="Easy", font=("Comic Sans MS", 9)).pack(side=LEFT, padx=28)
    Label(below_slider_frame, text="Medium", font=("Comic Sans MS", 9)).pack(side=LEFT, padx=28)
    Label(below_slider_frame, text="Hard", font=("Comic Sans MS", 9)).pack(side=LEFT, padx=28)

    # Play buttons calls the start quiz function which creates the Quiz class.
    play_btn = Button(main_screen, text="Play on Easy",
                    command=lambda: start_quiz(difficulty_names[int(slider.get())], current_user),
                    font=("Comic Sans MS", 10), width=20, height=2)
    play_btn.pack(pady=(30, 5))

    leaderboard_btn = Button(main_screen, text="Leaderboard", font=("Comic Sans MS", 10), width=20, height=2)
    leaderboard_btn.pack(pady=5)

    logout_btn = Button(main_screen, text="Log Out", command=startup_screen, font=("Comic Sans MS", 10), width=20, height=2)
    logout_btn.pack(pady=5)

    close_button = Button(main_screen, text="Exit", command=close_program, font=("Comic Sans MS", 10))
    close_button.pack(pady=(5, 20)) 

# Quiz class shows the questions and checks answers and tracks score.
class Quiz:
    # Runs when the class is created and called.
    # Defines all the variables for use later on in the class and calls show_question fucntion.
    def __init__(self, difficulty, username):
        self.difficulty = difficulty
        self.username = username
        self.score = 0
        self.question_no = 0
        self.questions = quiz_questions[difficulty]
        self.selected = StringVar()
        self.show_question()

    # Show_question function displays the question and options.
    def show_question(self):
        clear_screen()


        Label(main_screen, text=f"Score: {self.score}", font=("Comic Sans MS", 12)).pack(pady=10)
        Label(main_screen, text=f"Question {self.question_no + 1} of {len(self.questions)}", font=("Comic Sans MS", 10)).pack(pady=10)
        Label(main_screen, text=self.questions[self.question_no]["question"], font=("Courier New", 18, "bold")).pack(pady=30)

        self.selected.set(None)
        for option in self.questions[self.question_no]["options"]:
            Radiobutton(main_screen, text=option, variable=self.selected, value=option, font=("Comic Sans MS", 11)).pack()

        Button(main_screen, text="Submit", font=("Comic Sans MS", 10), width=15, height=2, command=self.submit).pack(pady=20)

    # Submit function checks for if an option is selected, is option is correct and if questions end.
    def submit(self):
        if self.selected.get() == None:
            messagebox.showwarning("No option chosen!", "Please select an answer!")
            return

        if self.selected.get() == self.questions[self.question_no]["answer"]:
            self.score += 1

        self.question_no += 1

        if self.question_no >= len(self.questions):
            self.end()
        else:
            self.show_question()

    # Shoes end screen with final scoore and main menu button.
    def end(self):
        clear_screen()

        Label(main_screen, text="Quiz Complete!", font=("Courier New", 28, "bold")).pack(pady=60)
        Label(main_screen, text=f"{self.username} scored {self.score} / {len(self.questions)}", font=("Comic Sans MS", 14)).pack()
        Button(main_screen, text="Main Menu", font=("Comic Sans MS", 10), width=15, height=2, command=choose_difficulty).pack(pady=20)
        
# Function to call the Quiz class which is called when play button is pressed.
def start_quiz(difficulty, username):
    Quiz(difficulty, username)

# Function to clear widgets off the window before creating new ones when the screen changes.
def clear_screen():
    for widget in main_screen.winfo_children():
        widget.destroy()

# Function to close program when exit buttons are pressed.
def close_program():
    if messagebox.askyesno("Exit", "Are you sure you want to quit?"):
        main_screen.destroy()

main_screen = Tk()
main_screen.geometry("800x600")
main_screen.title("Welcome Screen")

startup_screen()
main_screen.mainloop()
