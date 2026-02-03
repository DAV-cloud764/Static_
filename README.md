# Python Assignment - Documentation

This assignment contains two Python programs demonstrating different programming concepts. Below is a step-by-step explanation of each program.

---

## 1. Event Handling with Tkinter (`event.py`)

### Overview
This program creates a simple graphical user interface (GUI) using Python's `tkinter` library that demonstrates event handling through button clicks.

### Step-by-Step Explanation

#### Step 1: Import the Required Library
```python
import tkinter as tk
```
- Imports the `tkinter` module and aliases it as `tk` for easier use
- `tkinter` is Python's standard library for creating GUI applications

#### Step 2: Define the Event Handler Function
```python
def on_button_click():
    label.config(text="Button clicked! Event handled successfully.")
```
- Defines a function that will be triggered when the button is clicked
- Uses `label.config()` to update the text displayed on the label
- This demonstrates event-driven programming: the function responds to user actions

#### Step 3: Create the Root Window
```python
root = tk.Tk()
root.title("Simple Event Handling")
root.geometry("400x200")
```
- `tk.Tk()` creates the main application window
- `title()` sets the window title to "Simple Event Handling"
- `geometry()` sets the window size to 400 pixels wide by 200 pixels tall

#### Step 4: Create and Add a Label
```python
label = tk.Label(root, text="Click the button", font=("Arial", 14))
label.pack(pady=20)
```
- Creates a label widget with initial text "Click the button"
- Sets the font to Arial with size 14
- `pack()` adds the label to the window with padding (pady=20 adds vertical space)

#### Step 5: Create and Add a Button
```python
button = tk.Button(root, text="Click Me", command=on_button_click)
button.pack()
```
- Creates a button widget with text "Click Me"
- `command=on_button_click` connects the button to the event handler function
- When clicked, the button will call `on_button_click()`
- `pack()` adds the button to the window below the label

#### Step 6: Start the Application
```python
root.mainloop()
```
- Starts the event loop that keeps the GUI window open and responsive
- The program waits for user interactions (like button clicks)
- The window remains open until the user closes it

### How It Works
1. The program displays a window with a label and a button
2. User clicks the button
3. The `on_button_click()` function is triggered automatically
4. The label text changes to "Button clicked! Event handled successfully."

---

## 2. Recursive Function (`recrusive_function.py`)

### Overview
This program demonstrates recursion by calculating the sum of numbers in a sequence that decreases by 2 (e.g., 10 + 8 + 6 + 4 + 2 + 0).

### Step-by-Step Explanation

#### Step 1: Define the Recursive Function
```python
def sum_num(n):
    if n <= 0:  # base case
        return 0
    return n + sum_num(n - 2)  # recursive case
```

#### Step 2: Understanding the Base Case
```python
if n <= 0:  # base case
    return 0
```
- The base case is the stopping condition for recursion
- When `n` is 0 or less, the function returns 0 and stops recursing
- Without a base case, the function would call itself infinitely

#### Step 3: Understanding the Recursive Case
```python
return n + sum_num(n - 2)  # recursive case
```
- The recursive case makes the function call itself with a smaller value
- Subtracts 2 from `n` before calling the function again
- Adds the current value of `n` to the result of the recursive call

### How It Works - Example with `sum_num(10)`

```
sum_num(10)
= 10 + sum_num(8)
= 10 + (8 + sum_num(6))
= 10 + (8 + (6 + sum_num(4)))
= 10 + (8 + (6 + (4 + sum_num(2))))
= 10 + (8 + (6 + (4 + (2 + sum_num(0)))))
= 10 + (8 + (6 + (4 + (2 + 0))))
= 10 + 8 + 6 + 4 + 2
= 30
```

### Call Stack Visualization
```
Level 1: sum_num(10) → calls sum_num(8)
Level 2: sum_num(8)  → calls sum_num(6)
Level 3: sum_num(6)  → calls sum_num(4)
Level 4: sum_num(4)  → calls sum_num(2)
Level 5: sum_num(2)  → calls sum_num(0)
Level 6: sum_num(0)  → returns 0 (base case reached)
```

### Notes
- The `print(sum_num(10))` statement at the end is indented inside the function body, which means it won't execute as intended in the current code
- To fix this, move the print statement outside the function and unindent it

---

## Running the Programs

### To Run the Event Handler Program:
```bash
python event.py
```
A GUI window will open. Click the button to see the event handling in action.

### To Run the Recursive Function Program:
```bash
python recrusive_function.py
```
(Note: The current code won't produce output due to the print statement placement. The function is defined but not called correctly.)

---

## Key Concepts Demonstrated

| Program | Concept | Description |
|---------|---------|-------------|
| event.py | Event-Driven Programming | Responds to user actions (button clicks) |
| event.py | GUI Development | Creates graphical user interface with tkinter |
| recrusive_function.py | Recursion | Function calls itself with smaller input |
| recrusive_function.py | Base Case | Condition that stops the recursion |
| recrusive_function.py | Call Stack | How function calls are nested and resolved |

---

## Summary

- **event.py**: Demonstrates GUI creation and event handling with a button click
- **recrusive_function.py**: Demonstrates recursive functions to sum numbers in a sequence
