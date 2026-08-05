# Author: Atharva Muley
# Date: 04/06/2026
# Purpose: Maths Game

# Space colour scheme.
background_color = "#0B1026"
text_color =	"white"
button_color = "#7C4DFF"
button_text = "white"
button_active = "#651FFF"
accent = "#00E5FF"

font = "Courier New"

# Importing tkinter library and other important components from tkinter and python.
from tkinter import *
import tkinter as tk
from tkinter import messagebox
import os
import random
from PIL import Image, ImageTk

# Setting global variable current_user to None for use later on.
current_user = None

# Creating a dictionary of quiz questions with a sub list of question, options and answers for each difficulty.
quiz_questions = {
    "Easy": [
        {
            "question": "Solve: x + 8 = 15",
            "options": ["6", "7", "8", "9"],
            "answer": "7"
        },
        {
            "question": "Solve: 4x = 36",
            "options": ["8", "9", "10", "12"],
            "answer": "9"
        },
        {
            "question": "Simplify: 5x + 2x - 4",
            "options": ["7x - 4", "7x + 4", "3x - 4", "5x - 4"],
            "answer": "7x - 4"
        },
        {
            "question": "Expand: 2(x + 5)",
            "options": ["2x + 5", "2x + 10", "7x", "10x"],
            "answer": "2x + 10"
        },
        {
            "question": "Find the perimeter of a square with side length 9 cm.",
            "options": ["18 cm", "27 cm", "36 cm", "81 cm"],
            "answer": "36 cm"
        },
        {
            "question": "Find the area of a rectangle measuring 8 cm × 6 cm.",
            "options": ["42 cm²", "46 cm²", "48 cm²", "56 cm²"],
            "answer": "48 cm²"
        },
        {
            "question": "A triangle has angles 40° and 65°. What is the third angle?",
            "options": ["70°", "75°", "80°", "85°"],
            "answer": "75°"
        },
        {
            "question": "A circle has a radius of 4 cm. What is its diameter?",
            "options": ["4 cm", "6 cm", "8 cm", "12 cm"],
            "answer": "8 cm"
        },
        {
            "question": "Differentiate: y = 7x",
            "options": ["0", "1", "7", "7x"],
            "answer": "7"
        },
        {
            "question": "Differentiate: y = x²",
            "options": ["x", "2", "2x", "x²"],
            "answer": "2x"
        }
    ],

    "Medium": [
        {
            "question": "Solve: 2x + 5 = 17",
            "options": ["5", "6", "7", "8"],
            "answer": "6"
        },
        {
            "question": "Factorise: x² + 7x + 12",
            "options": ["(x + 3)(x + 4)", "(x + 2)(x + 6)", "(x + 1)(x + 12)", "(x + 5)(x + 2)"],
            "answer": "(x + 3)(x + 4)"
        },
        {
            "question": "Expand: (x + 2)(x + 3)",
            "options": ["x² + 5x + 6", "x² + 6x + 5", "x² + x + 6", "x² + 5"],
            "answer": "x² + 5x + 6"
        },
        {
            "question": "Solve: x² = 49",
            "options": ["7", "-7", "7 and -7", "49"],
            "answer": "7 and -7"
        },
        {
            "question": "Find the area of a triangle with base 10 cm and height 8 cm.",
            "options": ["30 cm²", "40 cm²", "50 cm²", "80 cm²"],
            "answer": "40 cm²"
        },
        {
            "question": "A right triangle has sides 6 cm and 8 cm. Find the hypotenuse.",
            "options": ["9 cm", "10 cm", "11 cm", "12 cm"],
            "answer": "10 cm"
        },
        {
            "question": "Find the circumference of a circle with radius 7 cm (π = 22/7).",
            "options": ["22 cm", "44 cm", "66 cm", "88 cm"],
            "answer": "44 cm"
        },
        {
            "question": "A regular polygon has 10 sides. What is it called?",
            "options": ["Octogon", "Pentagon", "Nanogon", "Decagon"],
            "answer": "Decagon"
        },
        {
            "question": "Differentiate: y = 4x²",
            "options": ["4x", "8x", "8", "4"],
            "answer": "8x"
        },
        {
            "question": "Find the gradient of y = x² at x = 3.",
            "options": ["3", "6", "9", "12"],
            "answer": "6"
        }
    ],

    "Hard": [
        {
            "question": "Solve: x² = 81",
            "options": ["9", "-9", "9 and -9", "81"],
            "answer": "9 and -9"
        },
        {
            "question": "Factorise: x² + 9x + 20",
            "options": ["(x + 4)(x + 5)", "(x + 2)(x + 10)", "(x + 1)(x + 20)", "(x + 10)(x + 10)"],
            "answer": "(x + 4)(x + 5)"
        },
        {
            "question": "Solve: 4(x + 2) = 20",
            "options": ["2", "3", "4", "5"],
            "answer": "3"
        },
        {
            "question": "A rectangle has length 8 cm and width 5 cm. Find its area.",
            "options": ["26 cm²", "30 cm²", "40 cm²", "48 cm²"],
            "answer": "40 cm²"
        },
        {
            "question": "A square has an area of 144 cm². Find its perimeter.",
            "options": ["24 cm", "36 cm", "48 cm", "56 cm"],
            "answer": "48 cm"
        },
        {
            "question": "A cylinder has radius 3 cm and height 5 cm. Find its volume.",
            "options": ["30π cm³", "45π cm³", "60π cm³", "90π cm³"],
            "answer": "45π cm³"
        },
        {
            "question": "A right triangle has sides 5 cm, 12 cm and x cm. Find x.",
            "options": ["11 cm", "12 cm", "13 cm", "14 cm"],
            "answer": "13 cm"
        },
        {
            "question": "A regular polygon has an exterior angle of 30°. How many sides does it have?",
            "options": ["10", "12", "14", "16"],
            "answer": "12"
        },
        {
            "question": "Differentiate: y = 3x³",
            "options": ["3x²", "6x²", "9x²", "9x"],
            "answer": "9x²"
        },
        {
            "question": "Differentiate y = x² + 3x, then find the gradient at x = 2.",
            "options": ["5", "6", "7", "8"],
            "answer": "7"
        }
    ]
}

# Creating the start up screen with login and sign up buttons.
def main_menu():
    clear_screen()

    banner = ImageTk.PhotoImage(Image.open("Images/banner.png").resize((600, 150)))

    title = Label(main_screen, image=banner, bg=background_color)
    title.pack()

    title.image = banner

    login_button = Button(main_screen, text="Login", fg=button_text, bg=button_color, command=login_screen, font=(font, 15), width=20, height=3)
    login_button.pack(pady=30)

    signup_button = Button(main_screen, text="Signup", fg=button_text, bg=button_color, command=signup_screen, font=(font, 15), width=20, height=3)
    signup_button.pack(pady=20)

    close_button = Button(main_screen, text="Exit", fg=button_text, bg=button_color, command=close_program, font=(font, 15), width=10, height=2)
    close_button.pack(pady=20)

# Signup screen function diplays signup entry boxes allowing user to create a new account.
# This is called when user presses sign up button on start up screen.
def signup_screen():
    clear_screen()

    # Global variable for all the entry fields so they can be accessed from the sign up function.
    global username_entry, password_entry, con_password_entry

    title = Label(main_screen, text="Sign Up", fg=text_color, bg=background_color, font = (font, 30, "bold"))
    title.pack()

    username_label = Label(main_screen , text = "Enter desired username" , fg = text_color , bg = background_color , font = (font , 12 , "bold"))
    username_label.pack(pady = (20 , 0))
    username_entry = Entry(main_screen, width = 40)
    username_entry.pack()

    password_label = Label(main_screen, text="Create a new password", fg=text_color, bg=background_color, font = (font, 12, "bold"))
    password_label.pack(pady=(20,0))
    password_entry = Entry(main_screen, width = 40, show="*")
    password_entry.pack()

    con_password_label = Label(main_screen, text="Confirm password", fg=text_color, bg=background_color, font = (font, 12, "bold"))
    con_password_label.pack(pady=(20,0))
    con_password_entry = Entry(main_screen, width = 40,  show="*")
    con_password_entry.pack()

    sign_up_but = Button(main_screen, text="Sign Up", fg=button_text, bg=button_color, command=signup, font=(font, 12, "bold"), width=20, height=3)
    sign_up_but.pack(pady=20)

    back_but = Button(main_screen, text="Back",fg=button_text, bg=button_color, command=main_menu, font = (font, 12, "bold"), width = 10, height=2)
    back_but.pack()

# Function checks fields on signup screen and creates the account.
def signup():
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

    if len(username) > 15:
        messagebox.showerror("Error", "Username must be 15 characters or less.")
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
    
    main_menu()

# Login screen function displays entry fields and buttons for the login screen.
def login_screen():
    clear_screen()

    # Defining blobal variables for login entry fields so that they can be accesses from the login function below.
    global login_username, login_password

    title = Label(main_screen, text="Login", fg=text_color, bg=background_color, font = (font, 30, "bold"))
    title.pack()

    username_label = Label(main_screen, text="Enter username", fg=text_color, bg=background_color, font = (font, 10, "bold"))
    username_label.pack(pady=(20,0))
    login_username = Entry(main_screen, width = 30)
    login_username.pack()

    password_label = Label(main_screen, text="Enter password", fg=text_color, bg=background_color, font = (font, 10, "bold"))
    password_label.pack(pady=(20,0))
    login_password = Entry(main_screen, width = 30,  show="*")
    login_password.pack()

    login_but = Button(main_screen, text="Login", fg=button_text, bg=button_color, command=login, font=(font, 10, "bold"), width=20, height=3)
    login_but.pack(pady=20)

    back_but = Button(main_screen, text="Back", fg=button_text, bg=button_color, command=main_menu, font = (font, 10, "bold"), width=10, height=2)
    back_but.pack()

# Login function checks if username and password match the user.txt file and then continues to the choose difficulty screen.
def login():
     # Define global variable for current_user and assign it the value of username only if it is a valid username.
    # This allows me to use the variable in the quiz class and also for the leaderboard in the future.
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

    # Load and resize images.
    moon_img = ImageTk.PhotoImage(Image.open("Images/moon.png").resize((180, 180)))
    mars_img = ImageTk.PhotoImage(Image.open("Images/mars.png").resize((180, 180)))
    blackhole_img = ImageTk.PhotoImage(Image.open("Images/black_hole.png").resize((180, 180)))
    
    # List for image to change the image label along with difficulty.
    planet_images = [moon_img, mars_img, blackhole_img]

    planets = ["Moon", "Mars", "Black hole"]

    difficulty_names = ["Easy", "Medium", "Hard"]

    title = Label(main_screen, text="Choose Difficulty", bg=background_color, fg=text_color, font=(font, 20))
    title.pack(pady=(30, 5))

    subtitle = Label(main_screen, text="Drag the slider to pick your level", bg=background_color, fg=text_color, font=(font, 10))
    subtitle.pack()

    difficulty_label = Label(main_screen, text="Moon Challenge", bg=background_color, fg=text_color, font=(font, 28, "bold"))
    difficulty_label.pack(pady=(20, 2))

    planet_label = Label(main_screen, image=planet_images[0], bg="#503279")
    planet_label.pack(pady=15)

    # Changes the difficulty label and image label and play button in real time based on the slider for more dynamic user interface.
    def show_difficulty(value):
        i = int(float(value))
        difficulty_label.config(text=f"{planets[i]} challenge!")
        planet_label.config(image=planet_images[i])
        play_btn.config(text=f"Play {planets[i]} challenge")

    slider = Scale( main_screen , from_=0, to=2 , orient= HORIZONTAL , showvalue = False , command = show_difficulty , length=250)
    slider.pack()
    slider.set(0)

    # Labels for easy medium and hard jsut below the slider.
    below_slider_frame = Frame(main_screen, bg="#503279")
    below_slider_frame.pack()
    Label(below_slider_frame, text="Easy", bg="#503279", fg=text_color, font=(font, 9)).pack(side=LEFT, padx=28)
    Label(below_slider_frame, text="Medium", bg="#503279", fg=text_color, font=(font, 9)).pack(side=LEFT, padx=28)
    Label(below_slider_frame, text="Hard", bg="#503279", fg=text_color, font=(font, 9)).pack(side=LEFT, padx=28)

    # Play buttons calls the start quiz function which creates the Quiz class.
    play_btn = Button(main_screen, text="Moon Challenge", fg=button_text, bg=button_color,
                    command=lambda: start_quiz(difficulty_names[int(slider.get())], current_user),
                    font=(font, 10), width=30, height=2)
    play_btn.pack(pady=(30, 5))

    leaderboard_btn = Button(main_screen, text="Leaderboard", fg=button_text, bg=button_color, command=leaderboard_menu, font=(font, 10), width=20, height=2)
    leaderboard_btn.pack(pady=5)

    logout_btn = Button(main_screen, text="Log Out", fg=button_text, bg=button_color, command=main_menu, font=(font, 10), width=20, height=2)
    logout_btn.pack(pady=5)

    close_button = Button(main_screen, text="Exit", fg=button_text, bg=button_color, command=close_program, font=(font, 10))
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
        random.shuffle(self.questions)
        self.time_left = 30
        self.show_question()

    # Show_question function displays the question and options.
    def show_question(self):
        clear_screen()

        top_frame = Frame(main_screen, bg="black")
        top_frame.pack(fill="x", padx=20, pady=15)

        # Score timer and question number labels inside the top frame.
        Label(top_frame, text=f"Score: {self.score}", fg=text_color, bg="black", font=("Comic Sans MS", 12)).pack(side=LEFT)

        # Using self.timer_label instead of regular Label because I need to access it and configure it to change the time in the countdown function.
        self.timer_label = Label(top_frame, text=f"⏱ {self.time_left} seconds", fg=text_color, bg="black", font=("Comic Sans MS", 12))
        self.timer_label.pack()

        Label(top_frame, text=f"Question {self.question_no + 1} of {len(self.questions)}", fg=text_color, bg="black", font=("Comic Sans MS", 12)).pack(side=RIGHT)
    
        Label(main_screen, text=self.questions[self.question_no]["question"], bg="#402a79", fg=text_color, wraplength=500, justify="center", font=(font, 18, "bold")).pack(pady=30)

        answer_frame = Frame(main_screen, bg="#291b58")
        answer_frame.pack(pady=10)

        options = self.questions[self.question_no]["options"]
        random.shuffle(options)

        Button(answer_frame, text=options[0], fg=button_text, bg=button_color, command=lambda: self.submit(options[0]), font=("Comic Sans MS", 13)).grid(row=0, column=0, padx=20, pady=10)
        Button(answer_frame, text=options[1], fg=button_text, bg=button_color, command=lambda: self.submit(options[1]), font=("Comic Sans MS", 13)).grid(row=0, column=1, padx=20, pady=10)
        Button(answer_frame, text=options[2], fg=button_text, bg=button_color, command=lambda: self.submit(options[2]), font=("Comic Sans MS", 13)).grid(row=1, column=0, padx=20, pady=10)
        Button(answer_frame, text=options[3], fg=button_text, bg=button_color, command=lambda: self.submit(options[3]), font=("Comic Sans MS", 13)).grid(row=1, column=1, padx=20, pady=10)

        if self.question_no == 0:
            self.countdown()

    # Submit function checks if option is correct and if all the questions are finished.
    def submit(self, answer):
        if answer == self.questions[self.question_no]["answer"]:
            self.score += 1

        self.question_no += 1

        if self.question_no >= len(self.questions):
            self.end()
        else:
            self.show_question()

    # Countdown function configures the timer label every 1000 ms or 1 second.
    def countdown(self):
        # If label doesn't exist due to the quiz ending when questions are finished the function gets called off to prevent error.
        if not self.timer_label.winfo_exists():
            return

        self.timer_label.config(text=f"⏱ {self.time_left} seconds")

        if self.time_left > 0 and self.question_no < len(self.questions):
            self.time_left -= 1
            main_screen.after(1000, self.countdown)    
        else:
            messagebox.showerror("Alert", "Times up!")
            self.end()

    # Shows end screen with final score, accuracy, rating and main menu button.
    def end(self):
        clear_screen()

        if self.score == 10:
            rating = "🏆 Math Master!"
        elif self.score >= 8:
            rating = "🌟 Excellent!"
        elif self.score >= 6:
            rating = "👍 Great Job!"
        elif self.score >= 4:
            rating = "🙂 Good Effort!"
        else:
            rating = "📚 Keep Practising!"

        accuracy = (self.score / len(self.questions)) * 100

        Label(main_screen, text="Quiz Complete!", fg=text_color, bg="#402a79", font=(font, 28, "bold")).pack(pady=60)
        Label(main_screen, text=f"{self.username} scored {self.score} / {len(self.questions)}", fg=text_color, bg=background_color, font=(font, 28)).pack()
        Label(main_screen, text=rating, fg="gold", bg=background_color, font=(font,24, "bold")).pack(pady=10)
        Label(main_screen, text=f"Accuracy: {accuracy}%", fg=text_color, bg=background_color, font=(font, 22)).pack()
        Button(main_screen, text="Main Menu", fg=button_text, bg=button_color, font=(font, 20), width=20, height=3, command=choose_difficulty).pack(pady=20)

        filepath = os.path.join(os.path.dirname(__file__), f"{self.difficulty}leaderboard.txt")

        # Saving username and scores into leaderboard.txt file.
        with open(filepath, "a") as file:
            file.write(f"{self.username},{self.score},{self.difficulty}\n")


# Displays easy, medium and hard leaderboard buttons.      
def leaderboard_menu():
    clear_screen()

    Label(main_screen, text="🏆 Leaderboards 🏆", fg="white", bg=background_color, font=(font, 35, "bold")).pack(pady=(40, 30))

    Button(main_screen, text="🌙 Moon Challenge Leaderboard!", fg=button_text, bg=button_color, font=(font, 20, "bold"), width=35, height=2, command=easy_leaderboard).pack(pady=30)
    Button(main_screen, text="🚀 Mars Challenge Leaderboard!", fg=button_text, bg=button_color, font=(font, 20, "bold"), width=35, height=2, command=medium_leaderboard).pack(pady=30)
    Button(main_screen, text="🕳️ Black Hole Challenge Leaderboard!", fg=button_text, bg=button_color, font=(font, 20, "bold"), width=40, height=2, command=hard_leaderboard).pack(pady=30)

    Button(main_screen, command=choose_difficulty, text="Exit", fg=text_color, bg=button_color, font=(font, 12), width=20, height=2).pack(pady=20)

# Function to display easy leaderboard.
def easy_leaderboard():
    clear_screen()

    users = []

    try:
        with open("Easyleaderboard.txt", "r") as file:
            for line in file:
                username, score, difficulty = line.strip().split(",")
                users.append([username, int(score), difficulty])
    except FileNotFoundError:
        messagebox.showerror("Error", "No scores are available!")

    # Sort the users list by the scores from highest to lowest.
    def get_score(player):
        return player[1]

    users.sort(key=get_score, reverse=True)

    Label(main_screen, text="🌙 Moon Challenge Leaderboard 🌙", fg="white", bg=background_color, font=(font, 30, "bold")).pack(pady=(40, 20))

    Label(main_screen, text="🏆Rank    |    Username    |    Score    |    Difficulty", fg="#f1c40f", bg=background_color, font=(font, 18, "bold")).pack(pady=10)

    rank = 1

    for username, score, difficulty in users[:10]:
        if rank == 1:
            medal = "🥇"
        elif rank == 2:
            medal = "🥈"
        elif rank == 3:
            medal = "🥉"
        else:
            medal = str(rank)


        Label(main_screen, text=f"{medal:<3}. {username:<15}{score:<8}{difficulty}", fg=text_color, bg=background_color, font=(font, 16), relief="solid", bd=2).pack(pady=5)
        rank = rank+1

    Button(main_screen, command=choose_difficulty, text="Exit", fg=text_color, bg=background_color, font=(font, 12)).pack()


# Display medium leaderboard.
def medium_leaderboard():
    clear_screen()

    users = []

    try:
        with open("Mediumleaderboard.txt", "r") as file:
            for line in file:
                username, score, difficulty = line.strip().split(",")
                users.append([username, int(score), difficulty])
    except FileNotFoundError:
        messagebox.showerror("Error", "No scores are available!")

    # Sort the users list by the scores from highest to lowest.
    def get_score(player):
        return player[1]

    users.sort(key=get_score, reverse=True)

    Label(main_screen, text="🚀 Mars Challenge Leaderboard 🚀", fg="white", bg=background_color, font=(font, 30, "bold")).pack(pady=(40, 20))
    
    Label(main_screen, text="🏆Rank    |    Username    |    Score    |    Difficulty", fg="#f1c40f", bg=background_color, font=(font, 18, "bold")).pack(pady=10)
    
    rank = 1
    
    for username, score, difficulty in users[:10]:
        if rank == 1:
            medal = "🥇"
        elif rank == 2:
            medal = "🥈"
        elif rank == 3:
            medal = "🥉"
        else:
            medal = str(rank)
        
        
        Label(main_screen, text=f"{medal:<3}. {username:<15}{score:<8}{difficulty}", fg=text_color, bg=background_color, font=(font, 16), relief="solid", bd=2).pack(pady=5)
        rank = rank+1

    Button(main_screen, command=choose_difficulty, text="Exit", fg=text_color, bg=background_color, font=(font, 12)).pack()

# Display hard leaderboard.
def hard_leaderboard():
    clear_screen()

    users = []

    try:
        with open("Hardleaderboard.txt", "r") as file:
            for line in file:
                username, score, difficulty = line.strip().split(",")
                users.append([username, int(score), difficulty])
    except FileNotFoundError:
        messagebox.showerror("Error", "No scores are available!")

    # Sort the users list by the scores from highest to lowest.
    def get_score(player):
        return player[1]

    users.sort(key=get_score, reverse=True)

    Label(main_screen, text="🕳️ Black Hole Challenge Leaderboard 🕳️", fg="white", bg=background_color, font=(font, 30, "bold")).pack(pady=(40, 20))
       
    Label(main_screen, text="🏆Rank    |    Username    |    Score    |    Difficulty", fg="#f1c40f", bg=background_color, font=(font, 18, "bold")).pack(pady=10)
       
    rank = 1

    for username, score, difficulty in users[:10]:
            if rank == 1:
                medal = "🥇"
            elif rank == 2:
                medal = "🥈"
            elif rank == 3:
                medal = "🥉"
            else:
                medal = str(rank)
            
            Label(main_screen, text=f"{medal:<3}. {username:<15}{score:<8}{difficulty}", fg=text_color, bg=background_color, font=(font, 16), relief="solid", bd=2).pack(pady=5)
            rank = rank+1

    Button(main_screen, command=choose_difficulty, text="Exit", fg=text_color, bg=background_color, font=(font, 12)).pack()

# Function to call the Quiz class which is called when play button is pressed.
def start_quiz(difficulty, username):
    Quiz(difficulty, username)

# Function to clear widgets off the window before creating new ones when the screen changes.
def clear_screen():
    for widget in main_screen.winfo_children():
        if widget != background_label:
            widget.destroy()

# Function to close program when exit buttons are pressed.
def close_program():
    if messagebox.askyesno("Exit", "Are you sure you want to quit?"):
        main_screen.destroy()

main_screen = Tk()
main_screen.geometry("800x700")
main_screen.title("Welcome Screen")
main_screen.configure(bg=background_color)
main_screen.resizable(False, False)

main_menu()

# Background image.
background_img = ImageTk.PhotoImage(Image.open("Images/background.png").resize((800,700)))

background_label = Label(main_screen, image=background_img)
background_label.place(x=0, y=0, relwidth=1, relheight=1)
background_label.lower()

main_screen.mainloop()