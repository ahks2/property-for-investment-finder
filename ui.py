import tkinter as tk
from tkinter import ttk
DEFAULT_CITY = "Your city"
DEFAULT_PRICE = "Desired Price"

class UI:
    def __init__(self) -> None:
        self.price = ""
        self.city = ""
        self.property_type = ""
        self.rooms = ""
        self.parking = True 

        self.root = tk.Tk()
        self.root.config(padx=20,pady=10)
        self.root.grid_columnconfigure(1, pad=20)
        self.root.grid_columnconfigure(2, pad=20)
        self.root.grid_rowconfigure(0, pad=30)
        self.root.grid_rowconfigure(1, pad=5)
        self.root.grid_rowconfigure(2, pad=5)
        self.root.grid_rowconfigure(3, pad=5)
        self.root.grid_rowconfigure(6, pad=30)
        self.root.title("Python Property Finder")


        self.img = tk.PhotoImage(file="Media/Villapng.png")
        self.canvas = tk.Canvas(self.root, width=320, height=200)
        self.canvas.create_image(160, 100, image=self.img)
        self.canvas.grid(row=0, column=1, columnspan=2)


        city_str = tk.Label(text="City :")
        city_str.grid(row=1, column=1, sticky=tk.W)
        self.city_entry = tk.Entry()
        self.city_entry.insert(0,DEFAULT_CITY)
        self.city_entry.grid(row=1, column=2, sticky=tk.EW)

        price_str = tk.Label(text="Price :")
        price_str.grid(row=2, column=1, sticky=tk.W)
        self.price_entry = tk.Entry()
        self.price_entry.insert(0,DEFAULT_PRICE)
        self.price_entry.grid(row=2, column=2, sticky=tk.EW)

        types = ["Apartment", "House", "Plain Field"]
        self.property_type_var = tk.StringVar(self.root)
        type_str = tk.Label(text="Type of Property :")
        type_str.grid(row=3, column=1, sticky=tk.W)
        self.type_menu = ttk.Combobox(self.root, textvariable=self.property_type_var, values=types, width=14, state="readonly")
        self.type_menu.set(types[0])
        self.type_menu.grid(row=3, column=2, sticky=tk.EW)

        # rooms_options = ["0", "1", "2","3", "4", "+5"]
        # self.rooms_var = tk.StringVar(self.root)
        # rooms_str = tk.Label(text="Number of rooms :")
        # rooms_str.grid(row=4, column=1, sticky=tk.W)
        # self.rooms_menu = ttk.Combobox(self.root, textvariable=self.rooms_var, values=rooms_options, width=14, state="readonly")
        # self.rooms_menu.set(rooms_options[2])
        # self.rooms_menu.grid(row=4, column=2, sticky=tk.EW)

        # parking_str = tk.Label(text="Parking :")
        # parking_str.grid(row=5, column=1, sticky=tk.W)
        # self.parking_var = tk.IntVar(self.root)
        # self.parking_var.set(1) 
        # self.parking_check = tk.Checkbutton(variable=self.parking_var)
        # self.parking_check.grid(row=5, column=2, sticky=tk.EW)

        search_button = tk.Button(text="Search", width=20, command=self.submit,bg="green yellow")
        search_button.grid(row=6, column=1, columnspan=2)

    def submit(self):
        self.property_type = self.property_type_var.get()
        self.city = self.city_entry.get()
        self.price = self.price_entry.get()
        # self.rooms = self.rooms_var.get()
        # self.parking = bool(self.parking_var.get())
        self.root.destroy()

    def start(self):
        self.root.mainloop()
        return self.property_type, self.city.lower(), self.price
