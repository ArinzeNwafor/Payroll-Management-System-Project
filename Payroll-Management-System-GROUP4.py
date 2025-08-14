import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import csv
import os

class PayrollManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Payroll Management System")
        
        # Set up file paths for data storage
        self.employees_file = "employees.csv"
        self.payroll_file = "payroll.csv"
        
        # Load stored data if available
        self.employees = self.load_employees()
        self.payroll_data = self.load_payroll_data()

        # Add background image with semi-transparent overlay
        self.set_background_image()

        # Create a header for the application
        self.header_frame = tk.Frame(self.root, bg="white")  # Set header frame background color to white
        self.header_frame.pack(fill="x", pady=20)

        self.header_label = tk.Label(self.header_frame, text="Payroll Management System", font=("Arial", 24, "bold"), fg="blue", bg="white")
        self.header_label.pack()

        # Create tabs
        self.tab_control = ttk.Notebook(self.root)
        self.tab_control.pack(expand=1, fill="both", padx=20, pady=20)

        self.employee_tab = ttk.Frame(self.tab_control)
        self.tab_control.add(self.employee_tab, text="Employees")

        self.payroll_tab = ttk.Frame(self.tab_control)
        self.tab_control.add(self.payroll_tab, text="Payroll")

        # Employee Tab - Fields for employee details
        self.employee_id = tk.StringVar()
        self.employee_name = tk.StringVar()
        self.employee_salary = tk.StringVar()

        tk.Label(self.employee_tab, text="Employee ID:", font=("Arial", 14)).grid(row=0, column=0, padx=20, pady=10)
        tk.Entry(self.employee_tab, textvariable=self.employee_id, font=("Arial", 14)).grid(row=0, column=1, padx=20, pady=10)

        tk.Label(self.employee_tab, text="Employee Name:", font=("Arial", 14)).grid(row=1, column=0, padx=20, pady=10)
        tk.Entry(self.employee_tab, textvariable=self.employee_name, font=("Arial", 14)).grid(row=1, column=1, padx=20, pady=10)

        tk.Label(self.employee_tab, text="Salary:", font=("Arial", 14)).grid(row=2, column=0, padx=20, pady=10)
        tk.Entry(self.employee_tab, textvariable=self.employee_salary, font=("Arial", 14)).grid(row=2, column=1, padx=20, pady=10)

        tk.Button(self.employee_tab, text="Add Employee", font=("Arial", 14), command=self.add_employee).grid(row=3, column=1, pady=20)

        # View Employees Button
        tk.Button(self.employee_tab, text="View Employees", font=("Arial", 14), command=self.view_employees).grid(row=4, column=1, pady=10)

        # Payroll Tab - Fields for payroll calculation
        self.payroll_id = tk.StringVar()
        self.payroll_salary = tk.StringVar()
        self.payroll_allowance = tk.StringVar()
        self.payroll_deduction = tk.StringVar()

        tk.Label(self.payroll_tab, text="Employee ID:", font=("Arial", 14)).grid(row=0, column=0, padx=20, pady=10)
        self.payroll_id_entry = ttk.Combobox(self.payroll_tab, textvariable=self.payroll_id, font=("Arial", 14))
        self.payroll_id_entry.grid(row=0, column=1, padx=20, pady=10)

        tk.Label(self.payroll_tab, text="Salary:", font=("Arial", 14)).grid(row=1, column=0, padx=20, pady=10)
        tk.Entry(self.payroll_tab, textvariable=self.payroll_salary, font=("Arial", 14), state="readonly").grid(row=1, column=1, padx=20, pady=10)

        tk.Label(self.payroll_tab, text="Allowance:", font=("Arial", 14)).grid(row=2, column=0, padx=20, pady=10)
        tk.Entry(self.payroll_tab, textvariable=self.payroll_allowance, font=("Arial", 14)).grid(row=2, column=1, padx=20, pady=10)

        tk.Label(self.payroll_tab, text="Deduction:", font=("Arial", 14)).grid(row=3, column=0, padx=20, pady=10)
        tk.Entry(self.payroll_tab, textvariable=self.payroll_deduction, font=("Arial", 14)).grid(row=3, column=1, padx=20, pady=10)

        tk.Button(self.payroll_tab, text="Calculate Payroll", font=("Arial", 14), command=self.calculate_payroll).grid(row=4, column=1, pady=20)

    def set_background_image(self):
        """Set a background image for the root window with opacity."""
        try:
            self.bg_image = Image.open("background.jpg")
            self.bg_image = self.bg_image.resize((self.root.winfo_screenwidth(), self.root.winfo_screenheight()), Image.Resampling.LANCZOS)
            self.bg_image_tk = ImageTk.PhotoImage(self.bg_image)
            
            # Create a canvas to display the background image
            self.canvas = tk.Canvas(self.root, width=self.root.winfo_screenwidth(), height=self.root.winfo_screenheight())
            self.canvas.place(x=0, y=0)
            self.canvas.create_image(0, 0, image=self.bg_image_tk, anchor="nw")
            
            # Semi-transparent overlay (white with some opacity)
            overlay_color = "#ffffff"  # White color
            self.canvas.create_rectangle(0, 0, self.root.winfo_screenwidth(), self.root.winfo_screenheight(),
                                        fill=overlay_color, stipple="gray50")  # "gray50" is a 50% transparency pattern

        except Exception as e:
            print(f"Error loading background image: {e}")
            messagebox.showwarning("Error", "Could not load the background image.")

    def add_employee(self):
        """Add employee details to the list of employees"""
        employee_id = self.employee_id.get()
        employee_name = self.employee_name.get()
        employee_salary = self.employee_salary.get()

        # Validate inputs
        if not employee_id or not employee_name or not employee_salary:
            messagebox.showwarning("Input Error", "Please fill in all fields.")
            return

        try:
            employee_salary = float(employee_salary)
        except ValueError:
            messagebox.showwarning("Input Error", "Salary must be a valid number.")
            return

        # Add employee to list
        self.employees.append({
            "ID": employee_id,
            "Name": employee_name,
            "Salary": employee_salary
        })

        # Update payroll tab employee list
        self.payroll_id_entry['values'] = [employee['ID'] for employee in self.employees]

        # Save employee data to CSV file
        self.save_employees()

        # Clear input fields in the employee tab
        self.employee_id.set("")
        self.employee_name.set("")
        self.employee_salary.set("")

        messagebox.showinfo("Success", f"Employee {employee_name} added successfully!")

    def save_employees(self):
        """Save employee data to the CSV file."""
        try:
            with open(self.employees_file, 'w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=["ID", "Name", "Salary"])
                writer.writeheader()
                writer.writerows(self.employees)
        except Exception as e:
            messagebox.showwarning("Error", f"Error saving employee data: {e}")

    def load_employees(self):
        """Load employee data from the CSV file."""
        if os.path.exists(self.employees_file):
            try:
                with open(self.employees_file, 'r') as file:
                    reader = csv.DictReader(file)
                    return [row for row in reader]
            except Exception as e:
                messagebox.showwarning("Error", f"Error loading employee data: {e}")
        return []

    def load_payroll_data(self):
        """Load payroll data from the CSV file."""
        if os.path.exists(self.payroll_file):
            try:
                with open(self.payroll_file, 'r') as file:
                    reader = csv.DictReader(file)
                    return {row["Employee ID"]: row for row in reader}
            except Exception as e:
                messagebox.showwarning("Error", f"Error loading payroll data: {e}")
        return {}

    def save_payroll_data(self):
        """Save payroll data to the CSV file."""
        try:
            with open(self.payroll_file, 'w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=["Employee ID", "Net Salary"])
                writer.writeheader()
                for emp_id, data in self.payroll_data.items():
                    writer.writerow({"Employee ID": emp_id, "Net Salary": data["Net Salary"]})
        except Exception as e:
            messagebox.showwarning("Error", f"Error saving payroll data: {e}")

    def view_employees(self):
        """Open a popup to view all employees"""
        if not self.employees:
            messagebox.showinfo("No Employees", "No employees have been added yet.")
            return
        
        # Create a new popup window
        popup = tk.Toplevel(self.root)
        popup.title("Employee List")
        popup.geometry("500x300")
        
        # Display employees in the popup
        text_widget = tk.Text(popup, font=("Arial", 12), width=50, height=15)
        text_widget.pack(padx=20, pady=20)

        # Add each employee's details to the text widget
        for emp in self.employees:
            text_widget.insert(tk.END, f"ID: {emp['ID']}, Name: {emp['Name']}, Salary: {emp['Salary']:.2f}\n")
        
        text_widget.config(state="disabled")  # Make the text widget read-only

    def calculate_payroll(self):
        """Calculate payroll (Net Salary) based on the employee ID"""
        payroll_id = self.payroll_id.get()
        payroll_allowance = self.payroll_allowance.get()
        payroll_deduction = self.payroll_deduction.get()

        # Validate inputs
        if not payroll_id:
            messagebox.showwarning("Input Error", "Please select an Employee ID.")
            return

        try:
            payroll_allowance = float(payroll_allowance)
            payroll_deduction = float(payroll_deduction)
        except ValueError:
            messagebox.showwarning("Input Error", "Allowance and Deduction must be valid numbers.")
            return

        # Find employee in the list
        employee = next((emp for emp in self.employees if emp['ID'] == payroll_id), None)
        if not employee:
            messagebox.showwarning("Input Error", "Employee not found.")
            return

        payroll_salary = employee['Salary']

        # Calculate Net Salary
        net_salary = payroll_salary + payroll_allowance - payroll_deduction

        # Save payroll data (if needed) and display result
        self.payroll_data[payroll_id] = {"Net Salary": net_salary}
        self.save_payroll_data()

        messagebox.showinfo("Payroll Result", f"Employee {employee['Name']}'s Net Salary: {net_salary:.2f}")


if __name__ == "__main__":
    root = tk.Tk()
    payroll_system = PayrollManagementSystem(root)
    root.geometry("800x600")  # Increase the initial window size
    root.mainloop()
