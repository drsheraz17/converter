import tkinter as tk

# Function to convert inches to centimeters
def convert():
    try:
        inches = float(entry.get())
        cm = inches * 2.54
        result_label.config(text=f"{inches} inches = {cm:.2f} cm")
    except ValueError:
        result_label.config(text="Please enter a valid number")

# Create main window
root = tk.Tk()
root.geometry("400x400")
root.title("Length Converter App")

# Create widgets
title_label = tk.Label(root, text="Length Converter (Inches to Centimeters)", font=("Arial", 14))
title_label.pack(pady=10)

entry_label = tk.Label(root, text="Enter length in inches:")
entry_label.pack()

entry = tk.Entry(root)
entry.pack()

convert_button = tk.Button(root, text="Convert", command=convert, bg="lightblue")
convert_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12), fg="green")
result_label.pack()

# Run the app
root.mainloop()
