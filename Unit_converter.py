from tkinter import *
from tkinter import ttk
from tkinter import messagebox

# -------------------------
# Main Window
# -------------------------
root = Tk()
root.title("Unit Converter")
root.geometry("600x500")
root.resizable(False, False)
root.configure(bg="#0F766E")

# Center Window
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

x = int((screen_width / 2) - (600 / 2))
y = int((screen_height / 2) - (500 / 2))

root.geometry(f"600x500+{x}+{y}")

# -------------------------
# Heading
# -------------------------

Label(
    root,
    text="UNIT CONVERTER",
    font=("Arial",22,"bold"),
    bg="#0F766E",
    fg="white"
).pack(pady=15)

Label(
    root,
    text="Developed by Vedika Patel | Intern ID : CITS6292",
    font=("Arial",10),
    bg="#0F766E",
    fg="white"
).pack()

# -------------------------
# Variables
# -------------------------

category = StringVar()
from_unit = StringVar()
to_unit = StringVar()
value = StringVar()

# -------------------------
# Category
# -------------------------

Label(
    root,
    text="Category",
    bg="#0F766E",
    fg="white",
    font=("Arial",12,"bold")
).place(x=70,y=100)

category_box = ttk.Combobox(
    root,
    textvariable=category,
    state="readonly",
    width=25
)

category_box["values"] = (
    "Length",
    "Weight",
    "Temperature",
    "Time",
    "Area",
    "Volume"
)

category_box.current(0)

category_box.place(x=220,y=100)

# -------------------------
# Value
# -------------------------

Label(
    root,
    text="Enter Value",
    bg="#0F766E",
    fg="white",
    font=("Arial",12,"bold")
).place(x=70,y=150)

value_entry = Entry(
    root,
    textvariable=value,
    font=("Arial",12),
    width=28
)

value_entry.place(x=220,y=150)

# -------------------------
# From Unit
# -------------------------

Label(
    root,
    text="From",
    bg="#0F766E",
    fg="white",
    font=("Arial",12,"bold")
).place(x=70,y=200)

from_box = ttk.Combobox(
    root,
    textvariable=from_unit,
    state="readonly",
    width=25
)

from_box.place(x=220,y=200)

# -------------------------
# To Unit
# -------------------------

Label(
    root,
    text="To",
    bg="#0F766E",
    fg="white",
    font=("Arial",12,"bold")
).place(x=70,y=250)

to_box = ttk.Combobox(
    root,
    textvariable=to_unit,
    state="readonly",
    width=25
)

to_box.place(x=220,y=250)

# -------------------------
# Result Label
# -------------------------

result = Label(
    root,
    text="Result : ",
    font=("Arial",15,"bold"),
    bg="#0F766E",
    fg="yellow"
)

result.place(x=70,y=330)

# -------------------------
# Unit Data
# -------------------------

unit_data = {
    "Length": [
        "Meter",
        "Kilometer",
        "Centimeter",
        "Millimeter",
        "Inch",
        "Foot"
    ],

    "Weight": [
        "Kilogram",
        "Gram",
        "Pound"
    ],

    "Temperature": [
        "Celsius",
        "Fahrenheit",
        "Kelvin"
    ],

    "Time": [
        "Second",
        "Minute",
        "Hour"
    ],

    "Area": [
        "Square Meter",
        "Square Kilometer",
        "Acre"
    ],

    "Volume": [
        "Liter",
        "Milliliter",
        "Cubic Meter"
    ]
}


# -------------------------
# Update Units
# -------------------------

def update_units(event=None):

    units = unit_data[category.get()]

    from_box["values"] = units
    to_box["values"] = units

    from_box.current(0)
    to_box.current(1 if len(units) > 1 else 0)


category_box.bind("<<ComboboxSelected>>", update_units)

update_units()


# -------------------------
# Convert Function
# -------------------------

def convert():

    try:

        val = float(value.get())

        cat = category.get()
        frm = from_unit.get()
        to = to_unit.get()

        # -----------------
        # Length
        # -----------------

        if cat == "Length":

            factors = {
                "Meter":1,
                "Kilometer":1000,
                "Centimeter":0.01,
                "Millimeter":0.001,
                "Inch":0.0254,
                "Foot":0.3048
            }

            ans = val * factors[frm] / factors[to]

        # -----------------
        # Weight
        # -----------------

        elif cat == "Weight":

            factors = {
                "Kilogram":1,
                "Gram":0.001,
                "Pound":0.453592
            }

            ans = val * factors[frm] / factors[to]

        # -----------------
        # Time
        # -----------------

        elif cat == "Time":

            factors = {
                "Second":1,
                "Minute":60,
                "Hour":3600
            }

            ans = val * factors[frm] / factors[to]

        # -----------------
        # Area
        # -----------------

        elif cat == "Area":

            factors = {
                "Square Meter":1,
                "Square Kilometer":1000000,
                "Acre":4046.86
            }

            ans = val * factors[frm] / factors[to]

        # -----------------
        # Volume
        # -----------------

        elif cat == "Volume":

            factors = {
                "Liter":1,
                "Milliliter":0.001,
                "Cubic Meter":1000
            }

            ans = val * factors[frm] / factors[to]

        # -----------------
        # Temperature
        # -----------------

        elif cat == "Temperature":

            if frm == to:
                ans = val

            elif frm == "Celsius":

                if to == "Fahrenheit":
                    ans = (val * 9/5) + 32
                else:
                    ans = val + 273.15

            elif frm == "Fahrenheit":

                if to == "Celsius":
                    ans = (val - 32) * 5/9
                else:
                    ans = ((val - 32) * 5/9) + 273.15

            elif frm == "Kelvin":

                if to == "Celsius":
                    ans = val - 273.15
                else:
                    ans = ((val - 273.15) * 9/5) + 32

        result.config(text=f"Result : {round(ans,4)} {to}")

    except:

        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid number."
        )
# -------------------------
# Buttons
# -------------------------

convert_btn = Button(
    root,
    text="Convert",
    command=convert,
    bg="#4CAF50",
    fg="white",
    font=("Arial",12,"bold"),
    width=12
)

convert_btn.place(x=120, y=390)

def reset():

    value.set("")
    result.config(text="Result : ")

    category_box.current(0)
    update_units()

reset_btn = Button(
    root,
    text="Reset",
    command=reset,
    bg="#2196F3",
    fg="white",
    font=("Arial",12,"bold"),
    width=12
)

reset_btn.place(x=260, y=390)

exit_btn = Button(
    root,
    text="Exit",
    command=root.destroy,
    bg="#E74C3C",
    fg="white",
    font=("Arial",12,"bold"),
    width=12
)

exit_btn.place(x=400, y=390)

# -------------------------
# Start Application
# -------------------------

root.mainloop()