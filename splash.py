import tkinter as tk
from tkinter import ttk
from PIL import ImageTk, Image
class GradEx:
    def __init__(self):
        self.primary_color = "#3498db"
        self.secondary_color = "#2ecc71"
        self.accent_color = "#e74c3c"
        self.bg_color = "#ecf0f1"
        self.text_color = "#2c3e50"
        self.white = "#ffffff"
        
        self.loading_window = tk.Tk()
        self.create_loading_screen()
        self.loading_window.mainloop()
    
    def create_loading_screen(self):
        self.loading_window.title("GradEx Loading")
        self.loading_window.geometry("900x600")
        self.loading_window.configure(bg="#EADE8E")
        self.loading_window.resizable(False, False)
        
        x = (self.loading_window.winfo_screenwidth() - 900) // 2
        y = (self.loading_window.winfo_screenheight() - 600) // 2
        self.loading_window.geometry(f"900x600+{x}+{y}")
        
        main_frame = tk.Frame(self.loading_window, bg="white")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        logo_frame = tk.Frame(main_frame, bg="white")
        logo_frame.pack(pady=30)

        
        envelope_canvas = tk.Canvas(logo_frame, width=300, height=300, bg="white", highlightthickness=0)
        envelope_canvas.pack()
        reg_img = Image.open("IMAGES/gradexmain.png")  # Replace with correct path
        reg_img = reg_img.resize((942,333),Image.LANCZOS)
        reg_photo = ImageTk.PhotoImage(reg_img)
        envelope_canvas.create_image(150, 150, image=reg_photo) 
        self.logo_photo = reg_photo
        
        subtitle_label = tk.Label(main_frame, text="Your Growth, Our Commitment",
                                  font=("Times new roman", 14), fg="Green", bg="white")
        subtitle_label.place(x=290,y=310)
        
        progress_frame = tk.Frame(main_frame, bg="white")
        progress_frame.pack(pady=20, fill=tk.X)
        
        self.progress = ttk.Progressbar(progress_frame, orient=tk.HORIZONTAL, length=700, mode="determinate")
        self.progress.pack(pady=5)
        
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TProgressbar", thickness=30, troughcolor=self.bg_color, background=self.secondary_color)
        
        self.status_var = tk.StringVar(value="Initializing system...")
        status_label = tk.Label(progress_frame, textvariable=self.status_var, font=("Times new roman", 13,"bold"),
                                fg="black", bg="white")
        status_label.pack(pady=5)
        
        footer_frame = tk.Frame(main_frame, bg="white")
        footer_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=10)
        
        tk.Label(footer_frame, text="GradEx v2.5.0", font=("Arial", 10), fg="black",
                 bg="white").pack(side=tk.RIGHT)
        tk.Label(footer_frame, text="© 2025 GradEx Education Systems", font=("Arial", 10),
                 fg="black", bg="white").pack(side=tk.LEFT)

        self.loading_window.after(500, self.simulate_loading)

    def simulate_loading(self):
        steps = [
            ("Initializing system...", 15),
            ("Loading student database...", 35),
            ("Preparing grade calculations...", 55),
            ("Configuring reporting modules...", 75),
            ("Finalizing system setup...", 95),
            ("Ready to launch!", 100)
        ]
        
        def update(i=0):
            if i < len(steps):
                text, val = steps[i]
                self.status_var.set(text)
                self.progress['value'] = val
                self.loading_window.update_idletasks()
                self.loading_window.after(700, update, i + 1)
            else:
                self.loading_window.destroy()
                self.show_login_screen()
        
        update()
         # Add a label or message in the splash screen window
        tk.Label(self.loading_window, text="GradEx - Loading", font=("Helvetica", 24, "bold"),
                 fg=self.primary_color, bg=self.bg_color).pack(pady=100)

        # Simulate a loading process with a delay and then show the login screen
        self.loading_window.after(self.show_login_screen)  # Wait for 2 seconds before transitioning

        # Start the splash screen's mainloop
        self.loading_window.mainloop()
    # In the show_login_screen method, just initialize Login without passing self.loading_window
    def show_login_screen(self):
        from loginandsignup import AuthenticationSystem
        self.login_screen = AuthenticationSystem()  # Initialize Login class
        #self.login_screen.show_login_screen() 
    

# Run the app
if __name__ == "__main__":
    GradEx()
