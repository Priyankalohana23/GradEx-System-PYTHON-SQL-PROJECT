import tkinter as tk
from tkinter import ttk, messagebox,Toplevel
import sqlite3
import os
from PIL import Image, ImageTk

class ViewStudentResult:
    def __init__(self, root):
        self.root = root
        self.root.title("VIEW-RESULT")
        self.root.config(bg="#EADE8E")
        self.root.resizable(False, False)
        self.root.focus_force()
        window_width = 1230
        window_height = 670
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2)
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")

        canvas = tk.Canvas(self.root, width=1150, height=625, bg="white", highlightthickness=0)
        canvas.place(x=25, y=25)

        view_img = Image.open("IMAGES/viewresult.png")  # Replace with correct path
        view_img = view_img.resize((398, 370),Image.LANCZOS)
        view_photo = ImageTk.PhotoImage(view_img)
        canvas.create_image(650, 185, image=view_photo)
        self.logo_photo = view_photo

        # Back Button
        btn = tk.Button(canvas, text="🔙", font=("Helvitica", 40, "bold"), 
                command=self.on_click, bg="white", fg="#EADE8E", 
                borderwidth=0, cursor="hand2")
        btn.place(x=40, y=50)
 
        # Variables
        self.var_search = tk.StringVar()
        self.var_search_by = tk.StringVar()  # For dropdown selection
        self.var_id = ""
        
        # Set default search by option
        self.var_search_by.set("Roll No")
        
        # Title
        title_frame = tk.Frame(canvas, bg="white")
        title_frame.place(x=0, y=0, width=1000, height=80)
        
        #title_lb = tk.Label(title_frame, text="View Student Result", font=("times new roman", 25, "bold"), fg="black",bg="white")
        #title_lb.pack(pady=15)
        
        # Search Frame
        search_frame = tk.LabelFrame(canvas, text="Search Result", font=("times new roman", 15, "bold"), bd=2, relief=tk.RIDGE, bg="white")
        search_frame.place(x=70, y=210, width=1000, height=80)
        
        # Search by dropdown
        lbl_search_by = tk.Label(search_frame, text="Search By: ", font=("times new roman", 15), bg="#f0f0f0")
        lbl_search_by.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        combo_search = ttk.Combobox(search_frame, textvariable=self.var_search_by, font=("times new roman", 13), state="readonly")
        combo_search["values"] = ("Roll No", "Name", "Course")
        combo_search.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        combo_search.current(0)  # Set default to Roll No
        
        lbl_search = tk.Label(search_frame, text="Search: ", font=("times new roman", 15), bg="#f0f0f0")
        lbl_search.grid(row=0, column=2, padx=10, pady=10, sticky="w")
        
        # Search entry/combobox
        # This will switch between entry and combobox based on selection
        self.search_widget_frame = tk.Frame(search_frame, bg="#f0f0f0")
        self.search_widget_frame.grid(row=0, column=3, padx=10, pady=10, sticky="w")
        
        self.txt_search = tk.Entry(self.search_widget_frame, textvariable=self.var_search, font=("times new roman", 15), bg="lightyellow")
        self.txt_search.pack()
        
        # Roll number dropdown (initially hidden)
        self.combo_roll = ttk.Combobox(self.search_widget_frame, textvariable=self.var_search, font=("times new roman", 13), state="readonly")
        self.update_roll_list()  # Populate roll numbers
        
        # Name dropdown (initially hidden)
        self.combo_name = ttk.Combobox(self.search_widget_frame, textvariable=self.var_search, font=("times new roman", 13), state="readonly")
        self.update_name_list()  # Populate names
        
        # Course dropdown (initially hidden)
        self.combo_course = ttk.Combobox(self.search_widget_frame, textvariable=self.var_search, font=("times new roman", 13), state="readonly")
        self.update_course_list()  # Populate courses
        
        # Bind event to dropdown selection change
        combo_search.bind("<<ComboboxSelected>>", self.update_search_widget)
        
        btn_search = tk.Button(search_frame, text="Search", font=("times new roman", 12, "bold"), bg="#03a9f4", fg="white", cursor="hand2", command=self.search)
        btn_search.grid(row=0, column=4, padx=10, pady=10)
        
        btn_show_all = tk.Button(search_frame, text="Show All", font=("times new roman", 12, "bold"), bg="#4caf50", fg="white", cursor="hand2", command=self.show)
        btn_show_all.grid(row=0, column=5, padx=10, pady=10)
        
        btn_clear = tk.Button(search_frame, text="Clear", font=("times new roman", 12, "bold"), bg="#f44336", fg="white", cursor="hand2", command=self.clear)
        btn_clear.grid(row=0, column=6, padx=10, pady=10)
        
        btn_delete = tk.Button(search_frame, text="Delete", font=("times new roman", 12, "bold"), bg="#e91e63", fg="white", cursor="hand2", command=self.delete)
        btn_delete.grid(row=0, column=7, padx=10, pady=10)
        
        # Result Display Frame
        result_frame = tk.Frame(canvas, bd=2, relief=tk.RIDGE, bg="white")
        result_frame.place(x=150, y=300, width=860, height=320)
        
        # Scrollbars
        scroll_x = tk.Scrollbar(result_frame, orient=tk.HORIZONTAL)
        scroll_y = tk.Scrollbar(result_frame, orient=tk.VERTICAL)
        
        # Result Table
        self.result_table = ttk.Treeview(result_frame, columns=("roll", "name", "course", "marks_obtained", "full_marks", "percentage", "grade"), 
                                         xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.result_table.xview)
        scroll_y.config(command=self.result_table.yview)
        
        # Define columns
        self.result_table.heading("roll", text="Roll No.")
        self.result_table.heading("name", text="Name")
        self.result_table.heading("course", text="Course")
        self.result_table.heading("marks_obtained", text="Marks Obtained")
        self.result_table.heading("full_marks", text="Full Marks")
        self.result_table.heading("percentage", text="Percentage")
        self.result_table.heading("grade", text="Grade")
        
        self.result_table["show"] = "headings"
        
        # Set column widths
        self.result_table.column("roll", width=100)
        self.result_table.column("name", width=150)
        self.result_table.column("course", width=150)
        self.result_table.column("marks_obtained", width=120)
        self.result_table.column("full_marks", width=100)
        self.result_table.column("percentage", width=100)
        self.result_table.column("grade", width=80)
        
        self.result_table.pack(fill=tk.BOTH, expand=1)
        self.result_table.bind("<ButtonRelease-1>", self.get_cursor)
        
        # Load all data initially
        self.show()
    def on_click(self):
        from RESULT_MANAGEMENT import RMS
        # Open a new window and hide the current one
        self.new_win = Toplevel(self.root)
        self.root.withdraw()  # Hide the current window
        self.new_obj = RMS(self.new_win)  # Assuming RMS is another window class

        # Handle the close event
        self.new_win.protocol("WM_DELETE_WINDOW", self.show_main_window)

    def show_main_window(self):
        # Destroy the new window and bring the main window back
        self.new_win.destroy()    

    
    def update_search_widget(self, event=None):
        # Clear current widget
        for widget in self.search_widget_frame.winfo_children():
            widget.pack_forget()
        
        # Show appropriate widget based on selection
        if self.var_search_by.get() == "Roll No":
            self.update_roll_list()
            self.combo_roll.pack()
        elif self.var_search_by.get() == "Name":
            self.update_name_list()
            self.combo_name.pack()
        elif self.var_search_by.get() == "Course":
            self.update_course_list()
            self.combo_course.pack()
        else:
            self.txt_search.pack()
    
    def update_roll_list(self):
        try:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            cur.execute("SELECT DISTINCT roll FROM result ORDER BY roll")
            rows = cur.fetchall()
            
            roll_list = ["Select"]
            if len(rows) > 0:
                for row in rows:
                    roll_list.append(row[0])
            
            self.combo_roll["values"] = roll_list
            self.combo_roll.current(0)  # Set to "Select"
            con.close()
        except Exception as e:
            print(f"Error updating roll list: {str(e)}")
    
    def update_name_list(self):
        try:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            cur.execute("SELECT DISTINCT name FROM result ORDER BY name")
            rows = cur.fetchall()
            
            name_list = ["Select"]
            if len(rows) > 0:
                for row in rows:
                    name_list.append(row[0])
            
            self.combo_name["values"] = name_list
            self.combo_name.current(0)  # Set to "Select"
            con.close()
        except Exception as e:
            print(f"Error updating name list: {str(e)}")
    
    def update_course_list(self):
        try:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            cur.execute("SELECT DISTINCT course FROM result ORDER BY course")
            rows = cur.fetchall()
            
            course_list = ["Select"]
            if len(rows) > 0:
                for row in rows:
                    course_list.append(row[0])
            
            self.combo_course["values"] = course_list
            self.combo_course.current(0)  # Set to "Select"
            con.close()
        except Exception as e:
            print(f"Error updating course list: {str(e)}")
    
    def calculate_grade(self, percentage):
        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B+"
        elif percentage >= 60:
            return "B"
        elif percentage >= 50:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "F"
    
    def show(self):
        try:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            
            cur.execute("SELECT roll, name, course, marks_obtained, full_marks FROM result")
            rows = cur.fetchall()
            
            self.result_table.delete(*self.result_table.get_children())
            
            for row in rows:
                # Calculate percentage and grade
                try:
                    marks_obtained = float(row[3])
                    full_marks = float(row[4])
                    percentage = (marks_obtained / full_marks) * 100
                    percentage_str = f"{percentage:.2f}%"
                    grade = self.calculate_grade(percentage)
                except (ValueError, ZeroDivisionError):
                    percentage_str = "N/A"
                    grade = "N/A"
                
                # Insert data with calculated percentage and grade
                self.result_table.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4], percentage_str, grade))
            
            con.close()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error loading data: {str(e)}")
    
    def search(self):
        if self.var_search.get() == "" or self.var_search.get() == "Select":
            messagebox.showerror("Error", "Please select or enter search criteria")
            return
        
        try:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            
            search_field = ""
            if self.var_search_by.get() == "Roll No":
                search_field = "roll"
            elif self.var_search_by.get() == "Name":
                search_field = "name"
            elif self.var_search_by.get() == "Course":
                search_field = "course"
            
            cur.execute(f"SELECT roll, name, course, marks_obtained, full_marks FROM result WHERE {search_field}=?", (self.var_search.get(),))
            rows = cur.fetchall()
            
            if len(rows) == 0:
                messagebox.showerror("Error", "No record found")
                return
            
            self.result_table.delete(*self.result_table.get_children())
            
            for row in rows:
                # Calculate percentage and grade
                try:
                    marks_obtained = float(row[3])
                    full_marks = float(row[4])
                    percentage = (marks_obtained / full_marks) * 100
                    percentage_str = f"{percentage:.2f}%"
                    grade = self.calculate_grade(percentage)
                except (ValueError, ZeroDivisionError):
                    percentage_str = "N/A"
                    grade = "N/A"
                
                # Insert data with calculated percentage and grade
                self.result_table.insert("", tk.END, values=(row[0], row[1], row[2], row[3], row[4], percentage_str, grade))
            
            con.close()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error searching: {str(e)}")
    
    def clear(self):
        self.var_search.set("Select" if self.var_search_by.get() != "" else "")
        self.var_id = ""
    
    def get_cursor(self, event):
        cursor_row = self.result_table.focus()
        content = self.result_table.item(cursor_row)
        row = content['values']
        if len(row) > 0:
            self.var_search.set(row[0])
            self.var_id = row[0]
    
    def delete(self):
        if self.var_id == "":
            messagebox.showerror("Error", "Please select a record first")
            return
        
        confirm = messagebox.askyesno("Confirm", "Do you really want to delete this result?")
        if confirm:
            try:
                con = sqlite3.connect("rms.db")
                cur = con.cursor()
                
                cur.execute("DELETE FROM result WHERE roll=?", (self.var_id,))
                
                con.commit()
                con.close()
                
                messagebox.showinfo("Success", "Result deleted successfully")
                self.clear()
                self.show()
                self.update_roll_list()
                self.update_name_list()
                self.update_course_list()
                
            except Exception as e:
                messagebox.showerror("Error", f"Error deleting result: {str(e)}")

# Add this function to create a menu-based system to navigate between the different screens
def create_menu_system(root):
    # Create menu bar
    menu_bar = tk.Menu(root)
    root.config(menu=menu_bar)
    
    # Create menus
    student_menu = tk.Menu(menu_bar, tearoff=0)
    result_menu = tk.Menu(menu_bar, tearoff=0)
    report_menu = tk.Menu(menu_bar, tearoff=0)
    
    # Add menus to menu bar
    menu_bar.add_cascade(label="Student", menu=student_menu)
    menu_bar.add_cascade(label="Result", menu=result_menu)
    menu_bar.add_cascade(label="Reports", menu=report_menu)
    
    # Add commands to student menu
    student_menu.add_command(label="Add Student", command=lambda: open_add_student(root))
    student_menu.add_command(label="Manage Students", command=lambda: open_manage_students(root))
    
    # Add commands to result menu
    result_menu.add_command(label="Add Result", command=lambda: open_add_result(root))
    result_menu.add_command(label="View Results", command=lambda: open_view_results(root))
    
    # Add commands to report menu
    report_menu.add_command(label="Student Report", command=lambda: open_student_report(root))
    report_menu.add_command(label="Course Report", command=lambda: open_course_report(root))

# Functions to open different screens (placeholder implementations)
def open_add_student(root):
    # Clear current widgets
    for widget in root.winfo_children():
        widget.destroy()
    
    # Create menu
    create_menu_system(root)
    
    # Add "Add Student" screen code here
    tk.Label(root, text="Add Student Screen (To Be Implemented)", font=("times new roman", 20, "bold")).pack(pady=100)

def open_manage_students(root):
    # Clear current widgets
    for widget in root.winfo_children():
        widget.destroy()
    
    # Create menu
    create_menu_system(root)
    
    # Add "Manage Students" screen code here
    tk.Label(root, text="Manage Students Screen (To Be Implemented)", font=("times new roman", 20, "bold")).pack(pady=100)

def open_add_result(root):
    # Clear current widgets
    for widget in root.winfo_children():
        widget.destroy()
    
    # Create menu
    create_menu_system(root)
    
    # Create Add Result screen
    # Note: You'll need to adjust this import based on your actual file structure
    try:
        from results import Result
        Result(root)
    except ImportError:
        tk.Label(root, text="Add Result Screen (Import Error)", font=("times new roman", 20, "bold")).pack(pady=100)

def open_view_results(root):
    # Clear current widgets
    for widget in root.winfo_children():
        widget.destroy()
    
    # Create menu
    create_menu_system(root)
    
    # Create View Results screen
    ViewStudentResult(root)

def open_student_report(root):
    # Clear current widgets
    for widget in root.winfo_children():
        widget.destroy()
    
    # Create menu
    create_menu_system(root)
    
    # Add "Student Report" screen code here
    tk.Label(root, text="Student Report Screen (To Be Implemented)", font=("times new roman", 20, "bold")).pack(pady=100)

def open_course_report(root):
    # Clear current widgets
    for widget in root.winfo_children():
        widget.destroy()
    
    # Create menu
    create_menu_system(root)
    
    # Add "Course Report" screen code here
    tk.Label(root, text="Course Report Screen (To Be Implemented)", font=("times new roman", 20, "bold")).pack(pady=100)

# Main function
if __name__ == "__main__":
    root = tk.Tk()
    create_menu_system(root)  # Create menu system
    obj = ViewStudentResult(root)  # Start with View Results screen
    root.mainloop()