import tkinter as tk
from tkinter import ttk, messagebox,Toplevel
from PIL import Image, ImageTk
import sqlite3

class CourseClass:
    def __init__(self, root):
        self.root = root
        self.root.title("GRADEX-COURSE")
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


        canvas = tk.Canvas(self.root, width=553, height=555, bg="white", highlightthickness=0)
        canvas.place(x=80, y=60)

        canvas = tk.Canvas(self.root, width=1270, height=630, bg="white", highlightthickness=0)
        canvas.place(x=35, y=35)

        course_img = Image.open("IMAGES/course.png")  # Replace with correct path
        course_img = course_img.resize((553, 505),Image.LANCZOS)
        course_photo = ImageTk.PhotoImage(course_img)
        canvas.create_image(330, 145, image=course_photo) 
        self.logo_photo = course_photo

                # Back Button
        btn = tk.Button(canvas, text="🔙", font=("Helvitica", 40, "bold"), 
                command=self.on_click, bg="white", fg="#EADE8E", 
                borderwidth=0, cursor="hand2")
        btn.place(x=25, y=5)
       
        # VARIABLES
        self.var_course = tk.StringVar()
        self.var_duration = tk.StringVar()
        self.var_charges = tk.StringVar()
        self.search_var = tk.StringVar()

        # LABELS & ENTRIES
        tk.Label(self.root, text="Course Name", font=("goudy old style", 15, 'bold'), bg="white").place(x=40, y=305)
        tk.Label(self.root, text="Course Duration", font=("goudy old style", 15, 'bold'), bg="white").place(x=40, y=345)
        tk.Label(self.root, text="Course Charge", font=("goudy old style", 15, 'bold'), bg="white").place(x=40, y=385)
        tk.Label(self.root, text="Course Description", font=("goudy old style", 15, 'bold'), bg="white").place(x=40, y=425)

        self.txt_courseName = tk.Entry(self.root, textvariable=self.var_course, font=("goudy old style", 15), bg="lightyellow")
        self.txt_courseName.place(x=210, y=305, width=200)

        tk.Entry(self.root, textvariable=self.var_duration, font=("goudy old style", 15), bg="lightyellow").place(x=210, y=345, width=200)
        tk.Entry(self.root, textvariable=self.var_charges, font=("goudy old style", 15), bg="lightyellow").place(x=210, y=385, width=200)

        self.txt_description = tk.Text(self.root, font=("goudy old style", 15), bg="lightyellow")
        self.txt_description.place(x=210, y=425, width=500, height=130)

        # BUTTONS
        tk.Button(self.root, text="Add", command=self.add_course, font=("goudy old style", 15), bg="#4caf50", fg="white").place(x=190, y=575, width=110, height=40)
        tk.Button(self.root, text="Update", command=self.update_course, font=("goudy old style", 15), bg="#2196f3", fg="white").place(x=310, y=575, width=110, height=40)
        tk.Button(self.root, text="Delete", command=self.delete_course, font=("goudy old style", 15), bg="#f44336", fg="white").place(x=430, y=575, width=110, height=40)
        tk.Button(self.root, text="Clear", command=self.clear_course, font=("goudy old style", 15), bg="#607d8b", fg="white").place(x=550, y=575, width=110, height=40)

        # SEARCH
        tk.Label(self.root, text="Course Name", font=("goudy old style", 15), bg="white").place(x=720, y=180)
        tk.Entry(self.root, textvariable=self.search_var, font=("goudy old style", 15), bg="lightyellow").place(x=870, y=180, width=180)
        tk.Button(self.root, text="Search", command=self.search_course, font=("goudy old style", 15), bg="#4caf50", fg="white").place(x=1070, y=180, width=120, height=28)

        # TABLE
        self.C_frame = tk.Frame(self.root, bd=2, relief=tk.RIDGE)
        self.C_frame.place(x=720, y=220, width=570, height=400)

        scrollx = tk.Scrollbar(self.C_frame, orient=tk.HORIZONTAL)
        scrolly = tk.Scrollbar(self.C_frame, orient=tk.VERTICAL)
        self.CourseTable = ttk.Treeview(self.C_frame, columns=("C_Id", "Name", "Duration", "Charges", "Description"),
                                        xscrollcommand=scrollx.set, yscrollcommand=scrolly.set)
        scrollx.pack(side=tk.BOTTOM, fill=tk.X)
        scrolly.pack(side=tk.RIGHT, fill=tk.Y)
        scrollx.config(command=self.CourseTable.xview)
        scrolly.config(command=self.CourseTable.yview)

        self.CourseTable.heading("C_Id", text="C_Id")
        self.CourseTable.heading("Name", text="Name")
        self.CourseTable.heading("Duration", text="Duration")
        self.CourseTable.heading("Charges", text="Charges")
        self.CourseTable.heading("Description", text="Description")
        self.CourseTable["show"] = 'headings'
        self.CourseTable.column("C_Id", width=50)
        self.CourseTable.column("Name", width=120)
        self.CourseTable.column("Duration", width=100)
        self.CourseTable.column("Charges", width=100)
        self.CourseTable.column("Description", width=200)
        self.CourseTable.pack(fill=tk.BOTH, expand=1)
        self.CourseTable.bind("<ButtonRelease-1>", self.get_data)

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

    def add_course(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            if self.var_course.get() == "":
                messagebox.showerror("Error", "Course name should be required", parent=self.root)
                return
            cur.execute("INSERT INTO course (Name, Duration, Charges, Description) VALUES (?, ?, ?, ?)",
                        (self.var_course.get(), self.var_duration.get(), self.var_charges.get(),
                         self.txt_description.get("1.0", tk.END)))
            con.commit()
            self.show()
            messagebox.showinfo("Success", "Course Added Successfully", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def show(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM course")
            rows = cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert('', tk.END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Error fetching data: {e}")
        finally:
            con.close()

    def get_data(self, event):
        r = self.CourseTable.focus()
        content = self.CourseTable.item(r)
        row = content['values']
        if row:
            self.var_course.set(row[1])
            self.var_duration.set(row[2])
            self.var_charges.set(row[3])
            self.txt_description.delete("1.0", tk.END)
            self.txt_description.insert(tk.END, row[4])

    def update_course(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            if self.var_course.get() == "":
                messagebox.showerror("Error", "Course name should be required", parent=self.root)
                return
            cur.execute("UPDATE course SET Duration=?, Charges=?, Description=? WHERE Name=?",
                        (self.var_duration.get(), self.var_charges.get(),
                         self.txt_description.get("1.0", tk.END), self.var_course.get()))
            con.commit()
            self.show()
            messagebox.showinfo("Success", "Course Updated Successfully", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def delete_course(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            if self.var_course.get() == "":
                messagebox.showerror("Error", "Course name should be required", parent=self.root)
                return
            cur.execute("DELETE FROM course WHERE Name=?", (self.var_course.get(),))
            con.commit()
            self.show()
            self.clear_course()
            messagebox.showinfo("Success", "Course Deleted Successfully", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to {str(ex)}", parent=self.root)
        finally:
            con.close()

    def clear_course(self):
        self.var_course.set("")
        self.var_duration.set("")
        self.var_charges.set("")
        self.txt_description.delete("1.0", tk.END)
        self.search_var.set("")

    def search_course(self):
        con = sqlite3.connect("rms.db")
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM course WHERE Name LIKE ?", ('%' + self.search_var.get() + '%',))
            rows = cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert('', tk.END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Search error: {e}")
        finally:
            con.close()


# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    obj = CourseClass(root)
    root.mainloop()
