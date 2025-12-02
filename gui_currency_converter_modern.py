import requests
import customtkinter as ctk

API_KEY = "2f2f54b592ec32c4981613d4"
BASE_URL = "https://v6.exchangerate-api.com/v6/"

# Set appearance mode
ctk.set_appearance_mode("dark")        # "light" or "dark"
ctk.set_default_color_theme("blue")    # themes: blue, green, dark-blue


# Fetch all currencies
def get_all_currencies():
    url = f"{BASE_URL}{API_KEY}/codes"
    data = requests.get(url).json()

    if data["result"] == "success":
        return sorted([item[0] for item in data["supported_codes"]])

    return ["USD", "INR"]  # fallback


# Convert function
def convert_currency():
    amount = amount_entry.get()
    from_currency = from_combo.get()
    to_currency = to_combo.get()

    if not amount:
        result_label.configure(text="Enter an amount!")
        return

    try:
        amount = float(amount)
    except:
        result_label.configure(text="Invalid amount!")
        return

    url = f"{BASE_URL}{API_KEY}/pair/{from_currency}/{to_currency}"
    data = requests.get(url).json()

    if data["result"] != "success":
        result_label.configure(text="Conversion failed!")
        return

    rate = data["conversion_rate"]
    converted = rate * amount

    result_label.configure(
        text=f"{amount} {from_currency} = {converted:.2f} {to_currency}"
    )


# ---------------- GUI ----------------
app = ctk.CTk()
app.title("Modern Currency Converter")
app.geometry("450x470")

# Title
title = ctk.CTkLabel(app, text="💱 Currency Converter", font=("Arial", 24, "bold"))
title.pack(pady=20)

# Amount
amount_label = ctk.CTkLabel(app, text="Enter Amount:")
amount_label.pack()

amount_entry = ctk.CTkEntry(app, width=200, height=40, corner_radius=10)
amount_entry.pack(pady=10)

# Load currencies
currencies = get_all_currencies()

# From currency
from_label = ctk.CTkLabel(app, text="From Currency:")
from_label.pack()

from_combo = ctk.CTkComboBox(app, values=currencies, width=200, height=40, corner_radius=10)
from_combo.set("USD")
from_combo.pack(pady=10)

# To currency
to_label = ctk.CTkLabel(app, text="To Currency:")
to_label.pack()

to_combo = ctk.CTkComboBox(app, values=currencies, width=200, height=40, corner_radius=10)
to_combo.set("INR")
to_combo.pack(pady=10)

# Convert button
convert_button = ctk.CTkButton(
    app,
    text="Convert",
    command=convert_currency,
    width=150,
    height=45,
    corner_radius=12
)
convert_button.pack(pady=20)

# Result
result_label = ctk.CTkLabel(app, text="", font=("Arial", 18))
result_label.pack(pady=15)

app.mainloop()
