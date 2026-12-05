import tkinter as tk
from tkinter import messagebox
import json   # to save the hall to a file and read it back
import os     # to check whether the file exists

# =============================================================================
#  PART 1: LOGIC
#  The interface calls the 4 functions below. Once they are all written, the program works.
#  Seat statuses: "empty", "selected", "sold"
# =============================================================================

ROWS = {"A": 6, "B": 8, "C": 10, "D": 12, "E": 12, "F": 12, "G": 12, "H": 12}   # row letter -> number of seats
TICKET_PRICE = 150


def create_hall(ROWS):
    hall = {}
    for letter, count in ROWS.items():            # items splits each entry in two while going through the dictionary: A-6, B-8 and so on
        hall[letter] = ["empty"] * count          # now all the seats show as empty.
    return hall


def seat_clicked(hall, letter, index):
    if hall[letter][index] == 'empty':            # We used == here because we are comparing.
        hall[letter][index] = 'selected'          # Here we changed the value in the hall.

    elif hall[letter][index] == 'selected':
        hall[letter][index] = 'empty'
                                                  # We didn't handle the sold seats because their value can't be changed.


def selected_seats(hall):
    selected = []
    for letter, seats in hall.items():            # in the hall dictionary, A looks like ['empty', 'empty', 'empty', ...], so "seats" is the list of those values
        for index, status in enumerate(seats):    # enumerate gives the seat's status and its position together, i.e. whether it is selected or sold and which seat it is.
            if status == 'selected':
                selected.append(f"{letter}{index + 1}")  # we added 1 to the index because indexes start at 0 but our seat numbers start at 1.
    return selected


def buy(hall):
    for letter, seats in hall.items():
        for index, status in enumerate(seats):
            if status == 'selected':
                hall[letter][index] = 'sold'      # turned the selected seat into sold.


# --- Saving and loading ---
# The save file will sit in the same folder as this .py file.
SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hall_save.json")


def save_hall(hall):
    # Writes the hall dictionary to the file as it is.
    with open(SAVE_FILE, "w", encoding="utf-8") as file:
        json.dump(hall, file)


def load_hall():
    # If the save file exists, reads the hall from it; otherwise returns None.
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return None


# =============================================================================
#  PART 2: INTERFACE  (tkinter)
#  This part only draws the screen and passes clicks on to the functions above.
#  No decisions are made here; all the logic is above.
# =============================================================================

COLORS = {"empty": "#4caf50", "selected": "#ffc107", "sold": "#e53935"}

AISLE_AFTER = "D"   # one empty row is left after this row

hall = load_hall()                 # first check whether there is a saved hall

if hall is None:                   # if there is no save (the program is opened for the first time), create the hall from scratch
    hall = create_hall(ROWS)
    hall["A"][4] = 'sold'
    hall["B"][2] = 'sold'
    hall["B"][7] = 'sold'
    hall["C"][1] = 'sold'
    hall["C"][4] = 'sold'
    hall["C"][7] = 'sold'
    hall["D"][7] = 'sold'
    hall["D"][10] = 'sold'
    hall["E"][1] = 'sold'
    hall["E"][5] = 'sold'
    hall["E"][9] = 'sold'
    hall["F"][3] = 'sold'
    hall["G"][2] = 'sold'
    hall["G"][4] = 'sold'
    hall["G"][7] = 'sold'
    hall["G"][8] = 'sold'
    hall["G"][9] = 'sold'
    hall["G"][10] = 'sold'
    hall["G"][11] = 'sold'
    hall["H"][4] = 'sold'
    hall["H"][5] = 'sold'
    hall["H"][6] = 'sold'

buttons = {}      # same shape as hall: letter -> list of that row's seat boxes

window = tk.Tk()
window.title("Cinema Ticket System")
window.configure(padx=20, pady=20)

longest = max(ROWS.values())

# Screen
tk.Label(window, text="S C R E E N", bg="black", fg="white",
         font=("Arial", 12, "bold")).grid(row=0, column=0, columnspan=longest + 2,
                                          sticky="ew", pady=(0, 25))


def update_screen():
    """Looks at the statuses in the hall and refreshes the color of every box and the info text at the bottom."""
    for letter, seat_list in hall.items():
        for index, status in enumerate(seat_list):
            box = buttons[letter][index]
            box.config(bg=COLORS[status],
                       cursor="arrow" if status == "sold" else "hand2")

    selected_list = selected_seats(hall)
    if selected_list:
        total = len(selected_list) * TICKET_PRICE
        info.config(text=f"Selected: {', '.join(selected_list)}    Total: {total} TL")
    else:
        info.config(text="Click on a seat to select it")


def click(letter, index):
    seat_clicked(hall, letter, index)   # the decision is made in the logic part
    update_screen()                     # then the screen is refreshed


def buy_clicked():
    selected_list = selected_seats(hall)
    if not selected_list:
        messagebox.showwarning("Warning", "Please select a seat first.")
        return
    total = len(selected_list) * TICKET_PRICE
    confirm = messagebox.askyesno("Confirm", f"Seats: {', '.join(selected_list)}\n"
                                             f"Total: {total} TL\n\nDo you want to buy them?")
    if confirm:
        buy(hall)
        save_hall(hall)     # write to the file so the bought seats stay even after the program is closed
        update_screen()
        messagebox.showinfo("Success", "Your tickets have been bought. Enjoy the film!")


# Seat grid
if not hall:
    tk.Label(window, text="The seats will appear here once you write create_hall().",
             fg="red").grid(row=1, column=0, columnspan=longest + 2, pady=20)

row_no = 1   # which grid row the seat row will be placed in

for letter, seat_list in hall.items():
    # Row letter on the left and on the right
    tk.Label(window, text=letter, font=("Arial", 11, "bold"), width=2).grid(row=row_no, column=0)
    tk.Label(window, text=letter, font=("Arial", 11, "bold"), width=2).grid(row=row_no, column=longest + 1)

    offset = (longest - len(seat_list)) // 2     # to center the shorter rows
    buttons[letter] = []

    for index in range(len(seat_list)):
        # A Label is used instead of tk.Button: on a Mac, a Button's color can't be changed.
        box = tk.Label(window, text=str(index + 1), width=3, height=1,
                       relief="raised", bd=2, font=("Arial", 10))
        box.grid(row=row_no, column=1 + offset + index, padx=2, pady=2)

        # l=letter, i=index: so that every box remembers ITS OWN letter and index.
        # Without this, they would all use the last values from the loop (the lambda trap).
        box.bind("<Button-1>", lambda event, l=letter, i=index: click(l, i))
        buttons[letter].append(box)

    row_no += 1                                       # the next seat row goes one grid row down
    if letter == AISLE_AFTER:                         # leave one empty row after D
        window.grid_rowconfigure(row_no, minsize=25)  # give the empty row a height so it shows
        row_no += 1

# Bottom part: color legend, info text, buy button
bottom_row = row_no + 1

legend = tk.Frame(window)
legend.grid(row=bottom_row, column=0, columnspan=longest + 2, pady=(25, 5))
for status, label_text in [("empty", "Empty"), ("selected", "Selected"), ("sold", "Sold")]:
    tk.Label(legend, bg=COLORS[status], width=2, relief="raised").pack(side="left", padx=(10, 3))
    tk.Label(legend, text=label_text).pack(side="left")

info = tk.Label(window, font=("Arial", 11))
info.grid(row=bottom_row + 1, column=0, columnspan=longest + 2, pady=10)

tk.Button(window, text="Buy", font=("Arial", 11, "bold"),
          command=buy_clicked).grid(row=bottom_row + 2, column=0, columnspan=longest + 2)

update_screen()
window.mainloop()
