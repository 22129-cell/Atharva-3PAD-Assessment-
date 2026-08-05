#Author: Atharva Muley
#Date: 22/06/2026
#Purpose: Maths Game

from tkinter import *
import tkinter as tk
from tkinter import messagebox
import os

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
    username = login_username.get()
    password = login_password.get()

    filepath = os.path.join(os.path.dirname(__file__), "users.txt")

    try:
        with open(filepath, "r") as file:
            for line in file:
                stored_user, stored_pass = line.strip().split(",")

                if username == stored_user and password == stored_pass:
                    messagebox.showinfo("Success", "Login successful!")
                    choose_difficulty()
                    return

        messagebox.showerror("Error", "Invalid username or password")

    except FileNotFoundError:
        messagebox.showerror("Error", "No users registered")


def choose_difficulty():
    clear_screen()

    difficulty_names = ["Easy", "Medium", "Hard"]

    difficulty_label = Label(main_screen, text="Difficulty: Easy", font=("Arial", 14))
    difficulty_label.pack()

    def show_difficulty(value):
        difficulty_label.config(
            text=f"Difficulty: {difficulty_names[int(value)]}"
        )

    slider = Scale(
        main_screen,
        from_=0,
        to=2,
        orient=HORIZONTAL,
        showvalue=False,
        command=show_difficulty,
        length=250
    )

    slider.pack(pady=20)
    slider.set(0)

    leaderboard_but = Button(main_screen, text="Leaderboard", font = ("Comic Sans MS", 10))
    leaderboard_but.pack()

    logout_but = Button(main_screen, text="Log Out", command=main_menu, font = ("Comic Sans MS", 10))
    logout_but.pack()

    close_button = Button(main_screen, text="Exit", command=close_program)
    close_button.pack()

    difficulty = slider.get()
    
    return(difficulty)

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
