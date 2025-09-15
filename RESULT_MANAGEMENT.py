from tkinter import *
from PIL import ImageTk, Image
from course import CourseClass
from student import StudentClass
from results import Result
from view_results import ViewStudentResult
import sqlite3
from tkinter import messagebox

class RMS:
    def __init__(self, root):
        self.root = root
        # Initialize is_running flag here
        self.is_running = True
        
        self.root.title("GRADEX")
        self.root.resizable(False, False)
        self.root.config(bg="#EADE8E")
        window_width = 1350
        window_height = 720
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width // 2) - (window_width // 2)
        y = (screen_height // 2) - (window_height // 2)
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        canvas = Canvas(self.root, width=1310, height=680, bg="white", highlightthickness=0)
        canvas.place(x=20, y=20)

        # Load and Resize Icon
        try:
            logo_img = Image.open("IMAGES/glogo.png")
            logo_img = logo_img.resize((50, 50), Image.LANCZOS)
            self.logo_dash = ImageTk.PhotoImage(logo_img)
        except Exception as e:
            print(f"Error loading image: {e}")
            self.logo_dash = None

        # Title Label
        title = Label(self.root, text="  GRADEX ", compound=LEFT,
                      image=self.logo_dash,
                      padx=5, bd=7,
                      font=("Times new roman", 36, "bold"), fg="black", bg="white")
        title.place(x=40, y=20)

        # Menu Frame
        M_Frame = LabelFrame(self.root, text="Menu", font=("times new roman", 15, "bold"), bg="white")
        M_Frame.place(x=50, y=90, width=1180, height=80)
        
        # Hover Functions
        def zoom_in(e):
            e.widget.config(font=("goudy old style", 17, "bold"))
            e.widget.place_configure(width=220, height=45)
            e.widget.config( fg="white")

        def zoom_out(e):
            e.widget.config(font=("goudy old style", 15, "bold"))
            e.widget.place_configure(width=210, height=40)
            e.widget.config( fg="black")

        # Menu Buttons
        btn_course = Button(M_Frame, text="Course", font=("goudy old style", 15, "bold"),
                            bg="#EADE8E", fg="black", cursor="hand2", command=self.add_course)
        btn_course.place(x=25, y=5, width=210, height=40)
        btn_course.bind("<Enter>", zoom_in)
        btn_course.bind("<Leave>", zoom_out)

        btn_student = Button(M_Frame, text="Student", font=("goudy old style", 15, "bold"),
                             bg="#EADE8E", fg="black", cursor="hand2", command=self.add_student)
        btn_student.place(x=255, y=5, width=210, height=40)
        btn_student.bind("<Enter>", zoom_in)
        btn_student.bind("<Leave>", zoom_out)

        btn_result = Button(M_Frame, text="Result", font=("goudy old style", 15, "bold"),
                            bg="#EADE8E", fg="black", cursor="hand2", command=self.add_results)
        btn_result.place(x=485, y=5, width=210, height=40)
        btn_result.bind("<Enter>", zoom_in)
        btn_result.bind("<Leave>", zoom_out)

        btn_view = Button(M_Frame, text="View Results", font=("goudy old style", 15, "bold"),
                          bg="#EADE8E", fg="black", cursor="hand2", command=self.view_results)
        btn_view.place(x=715, y=5, width=210, height=40)
        btn_view.bind("<Enter>", zoom_in)
        btn_view.bind("<Leave>", zoom_out)

        btn_logout = Button(M_Frame, text="Logout", font=("goudy old style", 15, "bold"),
                            bg="#EADE8E", fg="black", cursor="hand2", command=self.logout_action)
        btn_logout.place(x=945, y=5, width=210, height=40)
        btn_logout.bind("<Enter>", zoom_in)
        btn_logout.bind("<Leave>", zoom_out)

        # Background Image (optional)
        try:
            bg_img = Image.open("IMAGES/gradexmain.png")
            bg_img = bg_img.resize((1100, 400), Image.LANCZOS)
            self.bg_photo = ImageTk.PhotoImage(bg_img)

            bg_label = Label(self.root, image=self.bg_photo, bd=0)
            bg_label.place(x=100, y=180)
        except Exception as e:
            print(f"Error loading background image: {e}")

        # Info Boxes
        self.label_course = Label(self.root, text="Total Courses\n[0]", font=("goudy old style", 20),
                                  bd=10, relief=RIDGE, bg="#e43b06", fg="white")
        self.label_course.place(x=240, y=590, width=300, height=100)

        self.label_student = Label(self.root, text="Total Students\n[0]", font=("goudy old style", 20),
                                   bd=10, relief=RIDGE, bg="#e43b06", fg="white")
        self.label_student.place(x=540, y=590, width=300, height=100)

        self.label_result = Label(self.root, text="Total Results\n[0]", font=("goudy old style", 20),
                                  bd=10, relief=RIDGE, bg="#e43b06", fg="white")
        self.label_result.place(x=840, y=590, width=300, height=100)

        # Periodic Update
        self.update_details()

    def update_details(self):
        if not self.is_running:
            return
            
        try:
            con = sqlite3.connect(database="rms.db")
            cur = con.cursor()

            cur.execute("SELECT * FROM course")
            cr = cur.fetchall()
            self.label_course.config(text=f"Total Courses\n[{len(cr)}]")

            cur.execute("SELECT * FROM student")
            st = cur.fetchall()
            self.label_student.config(text=f"Total Students\n[{len(st)}]")

            cur.execute("SELECT * FROM result")
            rs = cur.fetchall()
            self.label_result.config(text=f"Total Results\n[{len(rs)}]")

            # Only schedule one update, not two
            if self.is_running:
                self.root.after(200, self.update_details)
        except Exception as ex:
            # Only show error if still running
            if self.is_running:
                messagebox.showerror("Error", f"Error due to {str(ex)}")

    def logout_action(self):
        from loginandsignup import AuthenticationSystem
        response = messagebox.askyesno("Logout", "Are you sure you want to log out?")
        if response == YES:
            # Set is_running to False to stop updates
            self.is_running = False
            
            # Clear all widgets from the current window
            for widget in self.root.winfo_children():
                widget.destroy()
                
            # Recreate the authentication system in the same window
            self.auth_system = AuthenticationSystem(self.root)
            # No need to call anything else, AuthenticationSystem should handle showing the login screen

    def show_main_window(self):
        # Show the main window again and continue updates
        self.root.deiconify()
        self.is_running = True
        self.update_details()  # Restart updates

    def add_course(self):
        self.new_win = Toplevel(self.root)
        self.root.withdraw()
        self.new_obj = CourseClass(self.new_win)
        self.new_win.protocol("WM_DELETE_WINDOW", self.show_main_window)

    def add_student(self):
        self.new_win = Toplevel(self.root)
        self.root.withdraw()
        self.new_obj = StudentClass(self.new_win)
        self.new_win.protocol("WM_DELETE_WINDOW", self.show_main_window)

    def add_results(self):
        self.new_win = Toplevel(self.root)
        self.root.withdraw()
        self.new_obj = Result(self.new_win)
        self.new_win.protocol("WM_DELETE_WINDOW", self.show_main_window)

    def view_results(self):
        self.new_win = Toplevel(self.root)
        self.root.withdraw()
        self.new_obj = ViewStudentResult(self.new_win)
        self.new_win.protocol("WM_DELETE_WINDOW", self.show_main_window)

       


if __name__ == "__main__":
    root = Tk()
    obj = RMS(root)
    root.mainloop()
