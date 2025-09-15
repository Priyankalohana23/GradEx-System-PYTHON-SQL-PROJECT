import tkinter as tk
from tkinter import ttk, messagebox,Toplevel
import sqlite3
from PIL import Image, ImageTk

class Result:
    def __init__(self, root):
        
        self.root = root
        self.root.title("ADD-RESULT")
        self.root.config(bg="#EADE8E")
        self.root.resizable(False, False)
        self.root.focus_force()
        window_width = 1350
        window_height = 700
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2)
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")

        canvas = tk.Canvas(self.root, width=1270, height=630, bg="white", highlightthickness=0)
        canvas.place(x=35, y=35)

        res_img = Image.open("IMAGES/addresult.png")  # Replace with correct path
        res_img = res_img.resize((468, 357),Image.LANCZOS)
        res_photo = ImageTk.PhotoImage(res_img)
        canvas.create_image(650, 160, image=res_photo)
        self.logo_photo = res_photo

        # Back Button
        btn = tk.Button(canvas, text="🔙", font=("Helvitica", 40, "bold"), 
                command=self.on_click, bg="white", fg="#EADE8E", 
                borderwidth=0, cursor="hand2")
        btn.place(x=25, y=5)
 
        
        # Database Setup
        self.create_db()
                
        # Variables
        self.var_select_student = tk.StringVar()
        self.var_name = tk.StringVar()
        self.var_course = tk.StringVar()
        self.var_marks_obtained = tk.StringVar()
        self.var_full_marks = tk.StringVar()

        # --- Add Result Frame ---
        add_frame = tk.LabelFrame(canvas, text="Add Result", font=("goudy old style", 14, "bold"),
                                  bg="white", bd=2, relief=tk.GROOVE)
        add_frame.place(x=250, y=210, width=800, height=380)

        self.logo_img = Image.open("IMAGES/results.png")
        self.logo_img = self.logo_img.resize((250, 250), Image.LANCZOS)
        self.logo_img = ImageTk.PhotoImage(self.logo_img)
        lbl_img = tk.Label(add_frame, image=self.logo_img)
        lbl_img.place(x=500,y=40)

        # Field: Name
        tk.Label(add_frame, text="Name", font=("times new roman", 15), bg="white").grid(row=1, column=0, padx=10, pady=12, sticky="w")
        tk.Entry(add_frame, textvariable=self.var_name, font=("times new roman", 13), state="readonly", width=30, bg="lightyellow").grid(row=1, column=1, padx=10, pady=12, sticky="w")

        # Field: Course
        tk.Label(add_frame, text="Course", font=("times new roman", 15), bg="white").grid(row=2, column=0, padx=10, pady=12, sticky="w")
        tk.Entry(add_frame, textvariable=self.var_course, font=("times new roman", 13), state="readonly", width=30, bg="lightyellow").grid(row=2, column=1, padx=10, pady=12, sticky="w")

        # Field: Marks Obtained
        tk.Label(add_frame, text="Marks Obtained", font=("times new roman", 15), bg="white").grid(row=3, column=0, padx=10, pady=12, sticky="w")
        tk.Entry(add_frame, textvariable=self.var_marks_obtained, font=("times new roman", 13), bg="lightyellow", width=30).grid(row=3, column=1, padx=10, pady=12, sticky="w")

        # Field: Full Marks
        tk.Label(add_frame, text="Full Marks", font=("times new roman", 15), bg="white").grid(row=4, column=0, padx=10, pady=12, sticky="w")
        tk.Entry(add_frame, textvariable=self.var_full_marks, font=("times new roman", 13), bg="lightyellow", width=30).grid(row=4, column=1, padx=10, pady=12, sticky="w")

        tk.Button(add_frame, text="Submit", font=("times new roman", 13, "bold"),
          bg="white", width=10, cursor="hand2", command=self.add_result).place(x=170,y=295)
        tk.Button(add_frame, text="Clear", font=("times new roman", 13, "bold"),
          bg="white", width=10, cursor="hand2", command=self.clear).place(x=300,y=295)

        # Fields
        lbl_select = tk.Label(add_frame, text="Select Student", font=("times new roman", 15), bg="white")
        lbl_select.grid(row=0, column=0, padx=20, pady=20, sticky="w")
        
        combo_select = ttk.Combobox(add_frame, textvariable=self.var_select_student, font=("times new roman", 13), state="readonly")
        combo_select["values"] = self.get_student_roll_list()
        combo_select.grid(row=0, column=1, padx=10, pady=20, sticky="w")
        
        search_btn = tk.Button(add_frame, text="Search", font=("times new roman", 12, "bold"), 
                               bg="white", fg="black", cursor="hand2", command=self.search_student)
        search_btn.place(x=400, y=20, width=80, height=28)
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
       
    
    
    def create_db(self):
        try:
            # Connect to database
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            
            # Create result table if it doesn't exist
            cur.execute("""
                CREATE TABLE IF NOT EXISTS result (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    roll TEXT,
                    name TEXT,
                    course TEXT,
                    marks_obtained TEXT,
                    full_marks TEXT,
                    FOREIGN KEY (roll) REFERENCES student(roll)
                )
            """)
            
            con.commit()
            con.close()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error creating database: {str(e)}")
    
    def get_student_roll_list(self):
        try:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            
            cur.execute("SELECT roll FROM student")
            rows = cur.fetchall()
            
            roll_list = ["Select"]
            if len(rows) > 0:
                for row in rows:
                    roll_list.append(row[0])
            
            con.close()
            return roll_list
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching student rolls: {str(e)}")
            return ["Select"]
    
    def search_student(self):
        if self.var_select_student.get() == "Select":
            messagebox.showerror("Error", "Please select a student roll number")
        else:
            try:
                con = sqlite3.connect("rms.db")
                cur = con.cursor()
                
                cur.execute("SELECT name, course FROM student WHERE roll=?", (self.var_select_student.get(),))
                row = cur.fetchone()
                
                if row is None:
                    messagebox.showerror("Error", "No record found")
                else:
                    self.var_name.set(row[0])
                    self.var_course.set(row[1])
                    
                con.close()
            except Exception as e:
                messagebox.showerror("Error", f"Error searching student: {str(e)}")
    
    def add_result(self):
        if self.var_select_student.get() == "Select" or self.var_name.get() == "" or self.var_course.get() == "" or \
           self.var_marks_obtained.get() == "" or self.var_full_marks.get() == "":
            messagebox.showerror("Error", "All fields are required",parent=self.root)
        else:
            try:
                con = sqlite3.connect("rms.db")
                cur = con.cursor()
                
                # Check if result already exists
                cur.execute("SELECT * FROM result WHERE roll=?", (self.var_select_student.get(),))
                row = cur.fetchone()
                
                if row is not None:
                    option = messagebox.askyesno("Confirm", "Result already exists. Do you want to update?")
                    if option:
                        cur.execute("""
                            UPDATE result SET 
                            name=?, 
                            course=?, 
                            marks_obtained=?, 
                            full_marks=? 
                            WHERE roll=?
                        """, (
                            self.var_name.get(),
                            self.var_course.get(),
                            self.var_marks_obtained.get(),
                            self.var_full_marks.get(),
                            self.var_select_student.get()
                        ))
                        messagebox.showinfo("Success", "Result has been updated successfully")
                else:
                    cur.execute("""
                        INSERT INTO result (roll, name, course, marks_obtained, full_marks) VALUES (?, ?, ?, ?, ?)
                    """, (
                        self.var_select_student.get(),
                        self.var_name.get(),
                        self.var_course.get(),
                        self.var_marks_obtained.get(),
                        self.var_full_marks.get()
                    ))
                    messagebox.showinfo("Success", "Result has been added successfully")
                
                con.commit()
                con.close()
                self.clear()
                
            except Exception as e:
                messagebox.showerror("Error", f"Error adding result: {str(e)}")
    
    def clear(self):
        self.var_select_student.set("Select")
        self.var_name.set("")
        self.var_course.set("")
        self.var_marks_obtained.set("")
        self.var_full_marks.set("")
   

# Main function
if __name__ == "__main__":
    root = tk.Tk()
    obj = Result(root)
    root.mainloop()