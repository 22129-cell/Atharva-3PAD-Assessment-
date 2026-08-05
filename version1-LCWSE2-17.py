from tkinter import *
import tkinter as tk
from tkinter import messagebox


def main_menu():
    clear_screen()
    title = tk.Label(main_screen, text="Welcome to Math Mania!", font=("Courier New", 35, "bold"))
    title.pack()

    calc_img = tk.PhotoImage(file="calc1.png")

    img_label = Label(main_screen, image=calc_img)
    img_label.place(x=100, y=300)

    login_button = Button(main_screen, text="Login", font=("Comic Sans MS", 10), width=20, height=3)
    login_button.pack()
    login_button.place(x=300, y=200)

    signup_button = Button(main_screen, text="Signup", command=signup_screen, font=("Comic Sans MS", 10), width=20, height=3)
    signup_button.pack()
    signup_button.place(x=300, y=400)

def signup_screen():
    clear_screen()

    global username_entry, password_entry, con_password_entry

    title = tk.Label(main_screen, text="Sign Up", font = ("Comic Sans MS", 20))
    title.pack()

    username_label = tk.Label(main_screen, text="Enter desired username", font = ("Comic Sans MS", 10))
    username_label.pack()
    username_entry = tk.Entry(main_screen)
    username_entry.pack()

    password_label = tk.Label(main_screen, text="Create a new password", font = ("Comic Sans MS", 10))
    password_label.pack()
    password_entry = tk.Entry(main_screen)
    password_entry.pack()

    con_password_label = tk.Label(main_screen, text="Confirm password", font = ("Comic Sans MS", 10))
    con_password_label.pack()
    con_password_entry = tk.Entry(main_screen)
    con_password_entry.pack()

    signup_but = Button(main_screen, text="Sign Up", command=signup, font=("Comic Sans MS"))
    signup_but.pack()

    back_but = Button(main_screen, text="Back", command=main_menu, font = ("Comic Sans MS"))
    back_but.pack()

def signup():
    username = username_entry.get()
    password = password_entry.get()
    con_password = con_password_entry.get()

    if username == "" or password == "" or con_password == "":
        messagebox.showerror("Error", "Please fill in all fields!")
        return
    
    try:
        with open("users.txt", "r") as file:
            for line in file:
                stored_username, stored_password = line.strip().split(",")
                if stored_username == username:
                    messagebox.showerror("Error", "Username already exists try another one.")
                    return
    except FileNotFoundError:
        pass

    with open("users.txt", "a") as file:
        file.write(f"{username},{password}\n")

    messagebox.showinfo("Success", "Account created!")

def clear_screen():
    for widget in main_screen.winfo_children():
        widget.destroy()

main_screen = Tk()
main_screen.geometry("800x600")
main_screen.title("Welcome Screen")

main_menu()
main_screen.mainloop()
