import tkinter as tk
from tkinter import messagebox

# Function to display entered data
def submit_form():
    name = entry_name.get()
    age = entry_age.get()
    gender = gender_var.get()
    course = entry_course.get()
    address = text_address.get("1.0", tk.END)

    info = f"""
    Name: {name}
    Age: {age}
    Gender: {gender}
    Course: {course}
    Address: {address}
    """

    messagebox.showinfo("Student Details", info)


# Create main window
root = tk.Tk()
root.title("Student Registration Form")
root.geometry("400x450")

# Title Label
label_title = tk.Label(root, text="Student Registration Form", font=("Arial", 16))
label_title.pack(pady=10)

# Name
label_name = tk.Label(root, text="Name")
label_name.pack()
entry_name = tk.Entry(root)
entry_name.pack()

# Age
label_age = tk.Label(root, text="Age")
label_age.pack()
entry_age = tk.Entry(root)
entry_age.pack()

# Gender
label_gender = tk.Label(root, text="Gender")
label_gender.pack()

gender_var = tk.StringVar()

radio_male = tk.Radiobutton(root, text="Male", variable=gender_var, value="Male")
radio_female = tk.Radiobutton(root, text="Female", variable=gender_var, value="Female")
radio_other = tk.Radiobutton(root, text="Other", variable=gender_var, value="Other")

radio_male.pack()
radio_female.pack()
radio_other.pack()

# Course
label_course = tk.Label(root, text="Course")
label_course.pack()
entry_course = tk.Entry(root)
entry_course.pack()

# Address
label_address = tk.Label(root, text="Address")
label_address.pack()
text_address = tk.Text(root, height=4, width=30)
text_address.pack()

# Submit Button
submit_btn = tk.Button(root, text="Submit", command=submit_form)
submit_btn.pack(pady=10)

# Run application
root.mainloop()