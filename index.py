import tkinter as tk
import random
import string

# Function to generate password
def generate_password():
    length = int(length_entry.get()) if length_entry.get().isdigit() else 0
    
    if length <= 0:
        output_box.delete(0, tk.END)
        output_box.insert(0, "Enter valid length!")
        return
    
    characters = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(characters) for _ in range(length))
    
    output_box.delete(0, tk.END)
    output_box.insert(0, password)

# Tkinter window
window = tk.Tk()
window.title("Random Password Generator")
window.geometry("400x300")
window.config(bg="#AEDFF7")

# Heading
title_label = tk.Label(window, text="Random Password Generator", bg="#AEDFF7",
                       font=("Arial", 16, "bold"))
title_label.pack(pady=10)

# Frame for inputs
frame = tk.Frame(window, relief=tk.RAISED, borderwidth=3, bg="#EAF7CF")
frame.pack(pady=10)

# Label for length
length_label = tk.Label(frame, text="Enter Password Length:", bg="#EAF7CF",
                        font=("Arial", 12))
length_label.pack(pady=5)

# Entry for length
length_entry = tk.Entry(frame, width=20)
length_entry.pack()

# Generate button
generate_button = tk.Button(window, text="Generate Password", command=generate_password,
                            bg="black", fg="white", width=20)
generate_button.pack(pady=10)

# Output box
output_box = tk.Entry(window, width=40, font=("Arial", 12), justify="center")
output_box.pack(pady=10)


window.mainloop()
