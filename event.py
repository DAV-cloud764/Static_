import tkinter as tk


def on_button_click():
    label.config(text="Button clicked! Event handled successfully.")


root = tk.Tk()
root.title("Simple Event Handling")
root.geometry("400x200")

label = tk.Label(root, text="Click the button", font=("Arial", 14))
label.pack(pady=20)

button = tk.Button(root, text="Click Me", command=on_button_click)
button.pack()

root.mainloop()
