import tkinter as tk
from tkinter import ttk, messagebox,Toplevel
from PIL import Image, ImageTk
import sqlite3

class StudentClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1370x770+0+0")
        self.root.title("STUDENT")
        self.root.config(bg="#EADE8E")
        self.root.focus_force()
        
        canvas = tk.Canvas(self.root, width=1300, height=700, bg="white", highlightthickness=0)
        canvas.place(x=35, y=35)

        course_img = Image.open("IMAGES/student.png")  # Replace with correct path
        course_img = course_img.resize((541, 361),Image.LANCZOS)
        course_photo = ImageTk.PhotoImage(course_img)
        canvas.create_image(650, 130, image=course_photo) 
        self.logo_photo = course_photo


                # Back Button
        btn = tk.Button(canvas, text="🔙", font=("Helvitica", 40, "bold"), 
                command=self.on_click, bg="white", fg="#EADE8E", 
                borderwidth=0, cursor="hand2")
        btn.place(x=25, y=5)

        # VARIABLES
        self.var_roll = tk.StringVar()
        self.var_name = tk.StringVar()
        self.var_email = tk.StringVar()
        self.var_gender = tk.StringVar()
        self.var_dob = tk.StringVar()
        self.var_contact = tk.StringVar()
        self.var_course = tk.StringVar()
        self.var_a_date = tk.StringVar()
        self.var_state = tk.StringVar()
        self.var_city = tk.StringVar()
        self.var_pin = tk.StringVar()
        self.search_var = tk.StringVar()
        self.search_by = tk.StringVar()

        # STUDENT DETAILS FRAME
        student_frame = tk.LabelFrame(canvas, text="Student Details", font=("goudy old style", 12, "bold"), bg="white")
        student_frame.place(x=10, y=240, width=700, height=440)

        # Column 1
        tk.Label(student_frame, text="Roll No", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=20)
        tk.Label(student_frame, text="Name", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=60)
        tk.Label(student_frame, text="Email", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=100)
        tk.Label(student_frame, text="Gender", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=140)
        tk.Label(student_frame, text="DOB", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=180)
        
        # Column 1 Entry Fields
        tk.Entry(student_frame, textvariable=self.var_roll, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=20, width=200)
        tk.Entry(student_frame, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=60, width=200)
        tk.Entry(student_frame, textvariable=self.var_email, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=100, width=200)
        
        gender_combo = ttk.Combobox(student_frame, textvariable=self.var_gender, values=("Male", "Female", "Other"), 
                                  font=("goudy old style", 15), state="readonly", justify=tk.CENTER)
        gender_combo.place(x=150, y=140, width=200)
        gender_combo.current(0)
        
        tk.Entry(student_frame, textvariable=self.var_dob, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=180, width=200)
        
        # Column 2
        tk.Label(student_frame, text="Contact", font=("goudy old style", 15, "bold"), bg="white").place(x=360, y=20)
        tk.Label(student_frame, text="Course", font=("goudy old style", 15, "bold"), bg="white").place(x=360, y=60)
        tk.Label(student_frame, text="Admission Date", font=("goudy old style", 15, "bold"), bg="white").place(x=360, y=100)
        tk.Label(student_frame, text="State", font=("goudy old style", 15, "bold"), bg="white").place(x=360, y=140)
        tk.Label(student_frame, text="City", font=("goudy old style", 15, "bold"), bg="white").place(x=360, y=180)
        tk.Label(student_frame, text="PIN", font=("goudy old style", 15, "bold"), bg="white").place(x=360, y=220)
        
        # Column 2 Entry Fields
        tk.Entry(student_frame, textvariable=self.var_contact, font=("goudy old style", 15), bg="lightyellow").place(x=500, y=20, width=180)
        
        # Course selection combobox - this will be populated from database
        self.course_combo = ttk.Combobox(student_frame, textvariable=self.var_course, 
                                       font=("goudy old style", 15), state="readonly", justify=tk.CENTER)
        self.course_combo.place(x=500, y=60, width=180)
        self.fill_course()
        
        tk.Entry(student_frame, textvariable=self.var_a_date, font=("goudy old style", 15), bg="lightyellow").place(x=500, y=100, width=180)
        tk.Entry(student_frame, textvariable=self.var_state, font=("goudy old style", 15), bg="lightyellow").place(x=500, y=140, width=180)
        tk.Entry(student_frame, textvariable=self.var_city, font=("goudy old style", 15), bg="lightyellow").place(x=500, y=180, width=180)
        tk.Entry(student_frame, textvariable=self.var_pin, font=("goudy old style", 15), bg="lightyellow").place(x=500, y=220, width=180)
        
        # Address
        tk.Label(student_frame, text="Address", font=("goudy old style", 15, "bold"), bg="white").place(x=10, y=220)
        self.txt_address = tk.Text(student_frame, font=("goudy old style", 15), bg="lightyellow")
        self.txt_address.place(x=150, y=220, width=200, height=100)
        
        # BUTTONS
        btn_frame = tk.Frame(student_frame, bd=2, relief=tk.RIDGE, bg="white")
        btn_frame.place(x=10, y=350, width=670, height=50)
        
        tk.Button(btn_frame, text="Add", command=self.add_student, font=("goudy old style", 15), bg="#4caf50", fg="white").place(x=10, y=5, width=150, height=35)
        tk.Button(btn_frame, text="Update", command=self.update_student, font=("goudy old style", 15), bg="#2196f3", fg="white").place(x=175, y=5, width=150, height=35)
        tk.Button(btn_frame, text="Delete", command=self.delete_student, font=("goudy old style", 15), bg="#f44336", fg="white").place(x=340, y=5, width=150, height=35)
        tk.Button(btn_frame, text="Clear", command=self.clear_student, font=("goudy old style", 15), bg="#607d8b", fg="white").place(x=505, y=5, width=150, height=35)
        
        # SEARCH PANEL
        search_frame = tk.LabelFrame(canvas, text="Search Student", font=("goudy old style", 12, "bold"), bg="white")
        search_frame.place(x=720, y=240, width=570, height=440)
        
        # Search options
        cmb_search = ttk.Combobox(search_frame, textvariable=self.search_by, values=("Roll", "Name", "Email", "Contact", "Course"), 
                                  font=("goudy old style", 15), state="readonly", justify=tk.CENTER)
        cmb_search.place(x=10, y=10, width=150)
        cmb_search.current(0)
        
        tk.Entry(search_frame, textvariable=self.search_var, font=("goudy old style", 15), bg="lightyellow").place(x=170, y=10, width=230)
        tk.Button(search_frame, text="Search", command=self.search_student, font=("goudy old style", 15), bg="#4caf50", fg="white").place(x=410, y=10, width=150, height=30)
        
        # STUDENT TABLE
        table_frame = tk.Frame(self.root, bd=2, relief=tk.RIDGE)
        table_frame.place(x=765, y=350, width=550, height=350)
        
        scrollx = tk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scrolly = tk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.StudentTable = ttk.Treeview(table_frame, columns=("roll", "name", "email", "gender", "dob", "contact", 
                                                              "course", "admission", "state", "city", "pin", "address"),
                                         xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
        scrollx.pack(side=tk.BOTTOM, fill=tk.X)
        scrolly.pack(side=tk.RIGHT, fill=tk.Y)
        scrollx.config(command=self.StudentTable.xview)
        scrolly.config(command=self.StudentTable.yview)
        
        self.StudentTable.heading("roll", text="Roll No")
        self.StudentTable.heading("name", text="Name")
        self.StudentTable.heading("email", text="Email")
        self.StudentTable.heading("gender", text="Gender")
        self.StudentTable.heading("dob", text="DOB")
        self.StudentTable.heading("contact", text="Contact")
        self.StudentTable.heading("course", text="Course")
        self.StudentTable.heading("admission", text="Admission")
        self.StudentTable.heading("state", text="State")
        self.StudentTable.heading("city", text="City")
        self.StudentTable.heading("pin", text="PIN")
        self.StudentTable.heading("address", text="Address")
        
        self.StudentTable["show"] = 'headings'
        
        self.StudentTable.column("roll", width=100)
        self.StudentTable.column("name", width=150)
        self.StudentTable.column("email", width=150)
        self.StudentTable.column("gender", width=100)
        self.StudentTable.column("dob", width=100)
        self.StudentTable.column("contact", width=100)
        self.StudentTable.column("course", width=100)
        self.StudentTable.column("admission", width=120)
        self.StudentTable.column("state", width=100)
        self.StudentTable.column("city", width=100)
        self.StudentTable.column("pin", width=100)
        self.StudentTable.column("address", width=200)
        
        self.StudentTable.pack(fill=tk.BOTH, expand=1)
        self.StudentTable.bind("<ButtonRelease-1>", self.get_data)
        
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
        
    def fill_course(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT Name FROM course")
            rows = cur.fetchall()
            if len(rows) > 0:
                self.course_combo['values'] = [x[0] for x in rows]
                self.course_combo.current(0)
            else:
                self.course_combo['values'] = ["No Course Available"]
                self.course_combo.current(0)
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching course data: {e}")
        finally:
            con.close()
        
    def add_student(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            if self.var_roll.get() == "" or self.var_name.get() == "" or self.var_course.get() == "":
                messagebox.showerror("Error", "Roll No, Name and Course fields are required", parent=self.root)
                return
            
            # Check if roll number already exists
            cur.execute("SELECT * FROM student WHERE roll=?", (self.var_roll.get(),))
            row = cur.fetchone()
            if row is not None:
                messagebox.showerror("Error", "Roll No already exists", parent=self.root)
                return
                
            cur.execute("INSERT INTO student (roll, name, email, gender, dob, contact, course, admission_date, state, city, pin, address) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (self.var_roll.get(), self.var_name.get(), self.var_email.get(), self.var_gender.get(), 
                         self.var_dob.get(), self.var_contact.get(), self.var_course.get(), self.var_a_date.get(),
                         self.var_state.get(), self.var_city.get(), self.var_pin.get(), self.txt_address.get("1.0", tk.END)))
            con.commit()
            self.show()
            messagebox.showinfo("Success", "Student Added Successfully", parent=self.root)
            self.clear_student()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()
            
    def show(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM student")
            rows = cur.fetchall()
            self.StudentTable.delete(*self.StudentTable.get_children())
            for row in rows:
                self.StudentTable.insert('', tk.END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching student data: {e}")
        finally:
            con.close()
            
    def get_data(self, event):
        r = self.StudentTable.focus()
        content = self.StudentTable.item(r)
        row = content['values']
        if row:
            self.var_roll.set(row[0])
            self.var_name.set(row[1])
            self.var_email.set(row[2])
            self.var_gender.set(row[3])
            self.var_dob.set(row[4])
            self.var_contact.set(row[5])
            self.var_course.set(row[6])
            self.var_a_date.set(row[7])
            self.var_state.set(row[8])
            self.var_city.set(row[9])
            self.var_pin.set(row[10])
            self.txt_address.delete("1.0", tk.END)
            self.txt_address.insert(tk.END, row[11])
            
    def update_student(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            if self.var_roll.get() == "" or self.var_name.get() == "" or self.var_course.get() == "":
                messagebox.showerror("Error", "Roll No, Name and Course fields are required", parent=self.root)
                return
            
            cur.execute("SELECT * FROM student WHERE roll=?", (self.var_roll.get(),))
            row = cur.fetchone()
            if row is None:
                messagebox.showerror("Error", "Select a student from the list", parent=self.root)
                return
                
            cur.execute("UPDATE student SET name=?, email=?, gender=?, dob=?, contact=?, course=?, admission_date=?, state=?, city=?, pin=?, address=? WHERE roll=?",
                        (self.var_name.get(), self.var_email.get(), self.var_gender.get(), 
                         self.var_dob.get(), self.var_contact.get(), self.var_course.get(), self.var_a_date.get(),
                         self.var_state.get(), self.var_city.get(), self.var_pin.get(), self.txt_address.get("1.0", tk.END), self.var_roll.get()))
            con.commit()
            self.show()
            messagebox.showinfo("Success", "Student Updated Successfully", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()
            
    def delete_student(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            if self.var_roll.get() == "":
                messagebox.showerror("Error", "Roll No is required", parent=self.root)
                return
            
            cur.execute("SELECT * FROM student WHERE roll=?", (self.var_roll.get(),))
            row = cur.fetchone()
            if row is None:
                messagebox.showerror("Error", "Select a student from the list", parent=self.root)
                return
                
            option = messagebox.askyesno("Confirm", "Do you really want to delete this student?", parent=self.root)
            if option:
                cur.execute("DELETE FROM student WHERE roll=?", (self.var_roll.get(),))
                con.commit()
                self.show()
                self.clear_student()
                messagebox.showinfo("Success", "Student Deleted Successfully", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()
            
    def clear_student(self):
        self.var_roll.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Male")
        self.var_dob.set("")
        self.var_contact.set("")
        self.var_course.set("")
        self.var_a_date.set("")
        self.var_state.set("")
        self.var_city.set("")
        self.var_pin.set("")
        self.txt_address.delete("1.0", tk.END)
        
    def search_student(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            search_field = ""
            if self.search_by.get() == "Roll":
                search_field = "roll"
            elif self.search_by.get() == "Name":
                search_field = "name"
            elif self.search_by.get() == "Email":
                search_field = "email"
            elif self.search_by.get() == "Contact":
                search_field = "contact"
            elif self.search_by.get() == "Course":
                search_field = "course"
            
            if search_field == "":
                messagebox.showerror("Error", "Select search by option", parent=self.root)
                return
                
            cur.execute(f"SELECT * FROM student WHERE {search_field} LIKE ?", ('%' + self.search_var.get() + '%',))
            rows = cur.fetchall()
            if len(rows) > 0:
                self.StudentTable.delete(*self.StudentTable.get_children())
                for row in rows:
                    self.StudentTable.insert('', tk.END, values=row)
            else:
                messagebox.showinfo("Info", "No record found", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Search error: {e}")
        finally:
            con.close()

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    obj = StudentClass(root)
    root.mainloop()