import tkinter as tk
from tkinter import ttk, messagebox, Toplevel
from PIL import ImageTk, Image
import sqlite3

class AuthenticationSystem:
    def __init__(self, root=None):
        # Initialize variables
        self.bg_color = "#f0f0f0"
        self.primary_color = "#2e86de"
        self.white = "#ffffff"
        self.text_color = "#333333"
        
        # Initialize the main window
        if root is None:
            self.root = tk.Tk()
            self.is_main_window = True
        else:
            self.root = root
            self.is_main_window = False
            
        self.root.title("GradEx - Authentication")
        self.root.geometry("900x600")
        self.root.configure(bg=self.bg_color)
        self.root.resizable(False, False)
        
        # Center the window on the screen
        x = (self.root.winfo_screenwidth() - 900) // 2
        y = (self.root.winfo_screenheight() - 600) // 2
        self.root.geometry(f"900x600+{x}+{y}")
        
        # Create the left frame for the logo and branding
        self.create_left_frame()
        
        # Create the right frame for authentication forms
        self.right_frame = tk.Frame(self.root, width=450, height=600, bg="#EADE8E")
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH)
        self.right_frame.pack_propagate(False)
        
        # Default to showing the login form
        self.show_login_form()
        
        if self.is_main_window:
            self.root.mainloop()
    
    def create_left_frame(self):
        left_frame = tk.Frame(self.root, width=450, height=600, bg="#EADE8E")
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH)
        left_frame.pack_propagate(False)
        
        canvas = tk.Canvas(left_frame, width=410, height=560, bg="white", highlightthickness=0)
        canvas.place(x=20, y=20)
        
        logo_img = Image.open("IMAGES/GRADEXLOGO.png")
        logo_img = logo_img.resize((401, 138), Image.LANCZOS)
        self.logo_photo = ImageTk.PhotoImage(logo_img)
        
        cartoon_img = Image.open("IMAGES/Cartoon.png")
        cartoon_img = cartoon_img.resize((350, 350), Image.LANCZOS)
        self.cartoon_photo = ImageTk.PhotoImage(cartoon_img)
        
        canvas.create_image(205, 100, image=self.logo_photo)
        canvas.create_image(205, 320, image=self.cartoon_photo)
        canvas.create_text(205, 540, text="© 2025 GradEx. All rights reserved.",
                           font=("Times new roman", 10), fill="black")
    
    def clear_right_frame(self):
        # Clear all widgets from the right frame
        for widget in self.right_frame.winfo_children():
            widget.destroy()
    
    def show_login_form(self):
        self.clear_right_frame()
        
        canvas = tk.Canvas(self.right_frame, width=410, height=560, bg="white", highlightthickness=0)
        canvas.place(x=20, y=20)
        
        login_img = Image.open("IMAGES/Login.png")
        login_img = login_img.resize((260, 220), Image.LANCZOS)
        self.login_photo = ImageTk.PhotoImage(login_img)
        canvas.create_image(205, 125, image=self.login_photo)
        
        tk.Label(self.right_frame, text="Username", font=("Times new roman", 14, "bold"), bg=self.white).place(x=180, y=240)
        self.username_entry = tk.Entry(self.right_frame, font=("Arial", 14), width=25)
        self.username_entry.place(x=90, y=270)
        
        tk.Label(self.right_frame, text="Password", font=("Times new roman", 14, "bold"), bg=self.white).place(x=180, y=300)
        self.password_entry = tk.Entry(self.right_frame, font=("Arial", 14), width=25, show="*")
        self.password_entry.place(x=90, y=330)
        
        tk.Button(self.right_frame, text="Login", font=("Time new roman", 16, "bold"), bg="#EADE8E",
                  fg="black", command=self.login_action).place(x=125, y=380, width=220, height=40)
        
        forgot_button = tk.Button(self.right_frame, text="Forgot Password?", font=("Arial", 10), bg=self.white,
                                  fg="green", bd=0, command=self.show_forgot_password_form)
        forgot_button.place(x=260, y=355)
        
        tk.Label(self.right_frame, text="Not a Registered user?", font=("Times new roman", 10, "bold"),
                 fg=self.text_color, bg=self.white).place(x=80, y=430)
        
        tk.Button(self.right_frame, text="Register Now!", font=("Times new roman", 10, "bold"),
                  bg=self.white, fg="green", bd=0, command=self.show_signup_form).place(x=210, y=430)
    
    def show_signup_form(self):
        self.clear_right_frame()
        
        canvas = tk.Canvas(self.right_frame, width=410, height=560, bg="white", highlightthickness=0)
        canvas.place(x=20, y=20)
        
        reg_img = Image.open("IMAGES/register.png")
        reg_img = reg_img.resize((130, 120), Image.LANCZOS)
        self.reg_photo = ImageTk.PhotoImage(reg_img)
        canvas.create_image(210, 80, image=self.reg_photo)
        
        tk.Label(self.right_frame, text="REGISTER NOW!", font=("times new roman", 28, "bold"),
                 bg="white", fg="black").place(x=75, y=170)
        
        # Username
        tk.Label(self.right_frame, text="Username", font=("times new roman", 14, "bold"),
                 bg="white", fg="black").place(x=95, y=230)
        self.signup_username_entry = tk.Entry(self.right_frame, bd=2, relief="groove", 
                                       font=("times new roman", 12), bg="light yellow")
        self.signup_username_entry.place(x=190, y=230)
        
        # Email
        tk.Label(self.right_frame, text="Email", font=("times new roman", 14, "bold"),
                 bg="white", fg="black").place(x=95, y=270)
        self.signup_email_entry = tk.Entry(self.right_frame, bd=2, relief="groove", 
                                    font=("times new roman", 12), bg="light yellow")
        self.signup_email_entry.place(x=190, y=270)
        
        # Password
        tk.Label(self.right_frame, text="Password", font=("times new roman", 14, "bold"),
                 bg="white", fg="black").place(x=95, y=310)
        self.signup_password_entry = tk.Entry(self.right_frame, bd=2, relief="groove", 
                                       font=("times new roman", 12), bg="light yellow", show="*")
        self.signup_password_entry.place(x=190, y=310)
        
        # Confirm Password
        tk.Label(self.right_frame, text="Confirm", font=("times new roman", 14, "bold"),
                 bg="white", fg="black").place(x=95, y=350)
        self.signup_confirm_password_entry = tk.Entry(self.right_frame, bd=2, relief="groove", 
                                               font=("times new roman", 12), bg="light yellow", show="*")
        self.signup_confirm_password_entry.place(x=190, y=350)
        
        # Sign Up Button
        tk.Button(self.right_frame, text="Register", font=("times new roman", 16, "bold"),
                  bg="white", fg="black", bd=3, relief="raised", command=self.signup_action
                  ).place(x=145, y=390, width=200, height=40)
        
        # Back to Login Button
        tk.Button(self.right_frame, text="Back to Login", font=("times new roman", 10, "bold"),
                 bg="white", fg="green", bd=0, command=self.show_login_form).place(x=180, y=450)
    
    def show_forgot_password_form(self):
        self.clear_right_frame()
        
        canvas = tk.Canvas(self.right_frame, width=410, height=560, bg="white", highlightthickness=0)
        canvas.place(x=20, y=20)
        
        # Load image
        fp_img = Image.open("IMAGES/forgot.png")
        fp_img = fp_img.resize((150, 150), Image.LANCZOS)
        self.fp_photo = ImageTk.PhotoImage(fp_img)
        canvas.create_image(230, 140, image=self.fp_photo)
        
        tk.Label(self.right_frame, text="Forgot Password?", font=("Times new roman", 28, "bold"), 
                 bg="white").place(x=95, y=30)
        
        tk.Label(self.right_frame, text="Enter your Username:", font=("Times new roman", 16, "bold"), 
                 bg="white").place(x=40, y=250)
        self.forgot_username_entry = tk.Entry(self.right_frame, font=("Times new roman", 12), 
                                       bg="light yellow", width=20)
        self.forgot_username_entry.place(x=220, y=250)
        
        tk.Label(self.right_frame, text="Enter New Password:", font=("Times new roman", 16, "bold"), 
                 bg="white").place(x=40, y=290)
        self.forgot_new_pass_entry = tk.Entry(self.right_frame, font=("Times new roman", 12), 
                                       bg="light yellow", width=20, show="*")
        self.forgot_new_pass_entry.place(x=220, y=290)
        
        tk.Label(self.right_frame, text="Confirm Password:", font=("Times new roman", 16, "bold"), 
                 bg="white").place(x=40, y=330)
        self.forgot_confirm_pass_entry = tk.Entry(self.right_frame, font=("Times new roman", 12), 
                                          bg="light yellow", width=20, show="*")
        self.forgot_confirm_pass_entry.place(x=220, y=330)
        
        tk.Button(self.right_frame, text="Submit", font=("Times new roman", 16, "bold"), bg="white", 
                  fg="black", bd=3, relief="raised", command=self.reset_password_action).place(x=150, y=390, width=150, height=50)
        
        # Back to Login Button
        tk.Button(self.right_frame, text="Back to Login", font=("times new roman", 10, "bold"),
                 bg="white", fg="green", bd=0, command=self.show_login_form).place(x=180, y=450)
    
    def login_action(self):
        user = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not user or not password:
            messagebox.showwarning("Input Error", "All fields are required.")
            return
        
        try:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            cur.execute("SELECT * FROM users WHERE username=? AND password=?", (user, password))
            row = cur.fetchone()
            con.close()
            
            if row:
                messagebox.showinfo("Success", "Login successful!")
                self.root.destroy()
                self.open_main_menu()
            else:
                messagebox.showerror("Error", "Invalid username or password.")
        except Exception as e:
            messagebox.showerror("Error", f"Database error: {str(e)}")
    
    def signup_action(self):
        username = self.signup_username_entry.get().strip()
        email = self.signup_email_entry.get().strip()
        password = self.signup_password_entry.get().strip()
        confirm_password = self.signup_confirm_password_entry.get().strip()
        
        if not username or not email or not password or not confirm_password:
            messagebox.showwarning("Input Error", "All fields are required.")
            return
        
        if password != confirm_password:
            messagebox.showwarning("Password Error", "Passwords do not match.")
            return
        
        try:
            con = sqlite3.connect("rms.db")
            cur = con.cursor()
            
            # Create table if not exists
            cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT,
                    email TEXT,
                    password TEXT
                )
            """)
            
            # Check if username already exists
            cur.execute("SELECT * FROM users WHERE username=?", (username,))
            if cur.fetchone():
                messagebox.showwarning("Error", "Username already exists.")
                con.close()
                return
            
            # Insert into users
            cur.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                        (username, email, password))
            con.commit()
            messagebox.showinfo("Success", "Account created successfully!")
            con.close()
            self.show_login_form()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def reset_password_action(self):
        username = self.forgot_username_entry.get()
        new_pass = self.forgot_new_pass_entry.get()
        confirm_pass = self.forgot_confirm_pass_entry.get()
        
        if not username or not new_pass or not confirm_pass:
            messagebox.showwarning("Input Error", "All fields are required.")
            return
        
        if new_pass != confirm_pass:
            messagebox.showerror("Mismatch", "Passwords do not match.")
            return
        
        try:
            conn = sqlite3.connect("rms.db")
            cursor = conn.cursor()
            
            # Check if username exists
            cursor.execute("SELECT * FROM users WHERE username=?", (username,))
            if not cursor.fetchone():
                messagebox.showerror("Error", "Username not found.")
                conn.close()
                return
            
            cursor.execute("UPDATE users SET password=? WHERE username=?", (new_pass, username))
            conn.commit()
            
            if cursor.rowcount > 0:
                messagebox.showinfo("Success", "Password updated successfully.")
                conn.close()
                self.show_login_form()
            else:
                messagebox.showerror("Error", "Failed to update password.")
                conn.close()
                
        except Exception as e:
            messagebox.showerror("Error", f"Database error: {str(e)}")
    
    def open_main_menu(self):
        from RESULT_MANAGEMENT import RMS
        root = tk.Tk()
        root.withdraw()
        new_win = Toplevel(root)
        RMS(new_win)
if __name__ == "__main__":
    AuthenticationSystem()        
