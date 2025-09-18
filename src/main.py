from tkinter import *
from tkinter import messagebox
import json

# ************************************************** SAVE PASSWORD ************************************************** #

# Create a file
def create_file(data):
    """Create a json file."""
    with open('data.json', 'w') as file:
        json.dump(data, file, indent=4)

# Save password to a file
def save_password():
    """Save password to the json file."""
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()
    new_data = {website: {
        'email': email,
        'password': password
    }}

    # Show warning if any of the field is empty
    if not website or not email or not password:
        messagebox.showwarning(title='Missing Input',message='Please fill in all fields before continuing.')

    else:
        # Ask for confirmation
        is_ok = messagebox.askokcancel(
            title='Confirm Details',
            message=f'Website: {website}\nEmail: {email}\nPassword: {password}\n\nDo you want to save these details?'
        )

        if is_ok:
            try:
                # Read old data
                with open('data.json', 'r') as file:
                    data = json.load(file)
            except FileNotFoundError:
                # Create a json file
                create_file(new_data)
            else:
                # Update old data with new data
                data.update(new_data)
                # Save updated data
                create_file(data)
            finally:
                messagebox.showinfo(title='Success',message='Your details have been saved successfully.')
                # Clear the entries
                website_entry.delete(0, END)
                password_entry.delete(0, END)

# **************************************************** GUI SETUP **************************************************** #

BG_COLOR = '#fdfffc'
LABEL_COLOR = '#011627'
BUTTON_COLOR = '#0496ff'

# Setup window
window = Tk()
window.title('Password Manager')
window.config(bg=BG_COLOR, padx=70, pady=70)

# Get bg image
logo_img = PhotoImage(file='../img/bg_img.png')

# Create a canvas
canvas = Canvas(width=200, height=200, bg=BG_COLOR, highlightthickness=0)
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

# Create labels
website_label = Label(text='Website:', bg=BG_COLOR, fg=LABEL_COLOR)
website_label.grid(row=1, column=0)

email_label = Label(text='Email/Username:', bg=BG_COLOR, fg=LABEL_COLOR)
email_label.grid(row=2, column=0)

password_label = Label(text='Password:', bg=BG_COLOR, fg=LABEL_COLOR)
password_label.grid(row=3, column=0)

# Create entries
website_entry = Entry(width=40)
website_entry.focus()
website_entry.grid(row=1, column=1)

email_entry = Entry(width=53)
email_entry.insert(0, 'admin@gmail.com')
email_entry.grid(row=2, column=1, columnspan=2)

password_entry = Entry(width=40)
password_entry.grid(row=3, column=1)

# Create buttons
search_button = Button(text='Search', width=9, bg=BUTTON_COLOR, fg=LABEL_COLOR)
search_button.grid(row=1, column=2)

gen_pass_button = Button(text='Generate', width=9, bg=BUTTON_COLOR, fg=LABEL_COLOR)
gen_pass_button.grid(row=3, column=2)

add_button = Button(text='Add', width=45, bg=BUTTON_COLOR, fg=LABEL_COLOR, command=save_password)
add_button.grid(row=4, column=1, columnspan=2)

window.mainloop()
