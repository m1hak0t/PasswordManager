from tkinter import *
import random
from tkinter import messagebox
import pyperclip
import json
import requests


class PasswordManager():
    #Creates a simple GUI, there is no need to call eny methods to start, only cleate a Class object and pass arguments

    def __init__(self, server_ip, server_socket):
        ###requests
        self.socket = server_socket
        self.serveradress = server_ip
        self.session = requests.session()
        self.search_api = f"http://{self.serveradress}:{self.socket}/api/search"
        self.append_api = f"http://{self.serveradress}:{self.socket}/api/append"
        ###


        # ---------------------------- UI SETUP ------------------------------- #
        self.window = Tk()
        self.window.iconbitmap("icon.ico")
        self.window.title("Bricker's Password Manager")
        self.window.config(bg="white", pady=20, padx=20)
        self.window.minsize(420, 370)

        # CANVA

        self.canvas = Canvas(width=200, height=200, bg="white", highlightthickness="0")
        self.canvas.grid(row=1, column=2)

        # Image inside canvas

        self.image = PhotoImage(file="password keeper.png")
        self.canvas.create_image(100, 100, image=self.image)
        self.canvas_text = self.canvas.create_text(100, 185, text="", font=("Aerial", 10))

        # Lables

        # website lable r2 c1

        self.website_label = Label(text="Website:", font=("Aerial", 10,), bg="white")
        self.website_label.grid(row=2, column=1, sticky="E")

        # Email username label r3 c1

        self.email_label = Label(text="Email/Username:", font=("Aerial", 10,), bg="white")
        self.email_label.grid(row=3, column=1, sticky="E")

        # password label r4c1

        self.Password = Label(text="Password:", font=("Aerial", 10,), bg="white")
        self.Password.grid(row=4, column=1, sticky="E")

        # Fields

        # website field r2 c2 columnspan 2 35 width

        self.website_field = Entry()
        self.website_field.focus()
        self.website_field.config(width=22, )
        self.website_field.grid(row=2, column=2, columnspan=2, sticky="W")

        # email username field r3 c2 columnsppan 2 35 width

        self.email_field = Entry()
        self.email_field.config(width=22)
        self.email_field.grid(row=3, column=2, columnspan=2, sticky="W")

        # password r4 c2 width :21

        self.password_field = Entry()
        self.password_field.config(width=22)
        self.password_field.grid(row=4, column=2, columnspan=1, sticky="W")

        self.search_button = Button(text="Search", width=7, height=1, bd=2, command=self.search)
        self.search_button.grid(row=2, column=2, sticky="E")

        # Generate password r 4 c 3

        self.gen_button = Button(text="Generate", command=self.generate_password, border=0, borderwidth=2)
        self.gen_button.grid(row=4, column=2, sticky="E")

        # Add r5 c2 width 36 cilumnspun 2

        self.add_button = Button(text="Add")
        self.add_button.config(width=27, command=self.add_data)
        self.add_button.grid(row=6, column=2, columnspan=2, pady=5)

        self.window.mainloop()

    def add_data(self):

        self.clear_canvas_text()

        if self.website_field.get() != "" and self.password_field.get() != "" and self.email_field.get() != "":
            website = self.website_field.get()
            username = self.email_field.get()
            password = self.password_field.get()

            is_ok = messagebox.askokcancel(title=f"{website}", message=f"Save these details?:\n"
                                                                       f"Email/Username: {username}\n"
                                                                       f"Password: {password}")
            if is_ok:

                self.append_request(website, username, password)

                # Clear all the inputs

                self.website_field.delete(0, END)
                self.password_field.delete(0, END)
                self.email_field.delete(0, END)

                #Create a messegebox

                messagebox.showinfo(message="The password is saved!", title="Notification")

        else:
            self.canvas.itemconfig(self.canvas_text, text="Error, check the fields")
            messagebox.showerror(message="Error, check the fields", title="Eror")

    def generate_password(self):
        #Generates a password
        self.clear_canvas_text()

        letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
                   'u',
                   'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O',
                   'P',
                   'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
        numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

        if self.password_field.get() != "":
            self.password_field.delete("0", "end")

        nr_letters = random.randint(8, 10)
        nr_symbols = random.randint(2, 4)
        nr_numbers = random.randint(2, 4)

        letters_list = [random.choice(letters) for char in range(nr_letters)]
        symbols_list = [random.choice(symbols) for char in range(nr_symbols)]
        numbers_list = [random.choice(numbers) for char in range(nr_numbers)]
        password_list = (letters_list + symbols_list + numbers_list)
        random.shuffle(password_list)
        password = "".join(password_list)
        self.password_field.insert(INSERT, password)

        # AUTO- COPY the password

        pyperclip.copy(password)

    def search(self):
        #Uses method search request to get the data from server
        self.clear_canvas_text()

        self.password_field.delete(0, END)
        self.email_field.delete(0, END)

        website = self.website_field.get()
        website = self.search_request(website)
        if website != {}:
            self.email_field.insert(INSERT, website["email"])
            self.password_field.insert(INSERT, website["password"])
        else:
            self.canvas.itemconfig(self.canvas_text, text="Not found")

    def clear_canvas_text(self):
        #Every time when any exception raises there is a place where it is showed, this function just clears this place
        self.canvas.itemconfig(self.canvas_text, text="")

    def search_request(self, website):
        #Sends get request to a server to check is the data that user has put exists is the database
        header = {"Content-Type": "application/json"}
        params = {"website": f"{website}"}
        r = self.session.get(self.search_api, headers=header, params=params)
        return json.loads(r.text)
        # returns json {"email": "vladusprimatdsfgsdfgsdgus@gmail.com", "password": "assholesfdgsdxfgsdfg229"}
        # if data not found returns {}

    def append_request(self, website, email, password):
        #Sends a form with all the data that user has put, json module automatically handles when json repeats more than one time
        data = {"website": f"{website}", "email": f"{email}", "password": f"{password}"}
        header = {"Content-Type": "application/json"}
        r = self.session.post(self.append_api, headers=header, json=data)
        return r.text
        # returns + if success
