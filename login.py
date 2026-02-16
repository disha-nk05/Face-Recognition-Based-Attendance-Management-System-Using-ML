from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector

from register import Register
from main import face_recognition_system


class Login:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.state("zoomed")

        # ---------- BACKGROUND ----------
        self.bg = ImageTk.PhotoImage(
            file=r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\loginBg1.jpg"
        )
        Label(self.root, image=self.bg).place(x=0, y=0, relwidth=1, relheight=1)

        # ---------- FRAME ----------
        frame = Frame(self.root, bg="#002B53")
        frame.place(x=560, y=170, width=340, height=450)

        # ---------- ICON ----------
        img = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\log1.png"
        )
        img = img.resize((100, 100), Image.Resampling.LANCZOS)
        self.login_icon = ImageTk.PhotoImage(img)
        Label(frame, image=self.login_icon, bg="#002B53").place(x=120, y=10)

        # ---------- TITLE ----------
        Label(
            frame,
            text="Login",
            font=("times new roman", 20, "bold"),
            fg="white",
            bg="#002B53",
        ).place(x=140, y=110)

        # ---------- USERNAME ----------
        Label(
            frame,
            text="Email:",
            font=("times new roman", 15, "bold"),
            fg="white",
            bg="#002B53",
        ).place(x=30, y=160)

        self.txtuser = ttk.Entry(frame, font=("times new roman", 15, "bold"))
        self.txtuser.place(x=33, y=190, width=270)

        # ---------- PASSWORD ----------
        Label(
            frame,
            text="Password:",
            font=("times new roman", 15, "bold"),
            fg="white",
            bg="#002B53",
        ).place(x=30, y=230)

        self.txtpwd = ttk.Entry(frame, font=("times new roman", 15, "bold"), show="*")
        self.txtpwd.place(x=33, y=260, width=270)

        # ---------- LOGIN BUTTON ----------
        Button(
            frame,
            text="Login",
            command=self.login,
            font=("times new roman", 15, "bold"),
            bg="white",
            fg="#002B53",
        ).place(x=33, y=320, width=270, height=35)

        # ---------- REGISTER ----------
        Button(
            frame,
            text="Register",
            command=self.open_register,
            font=("times new roman", 10, "bold"),
            bg="#002B53",
            fg="white",
            bd=0,
        ).place(x=33, y=370, width=60)

        # ---------- FORGET ----------
        Button(
            frame,
            text="Forget",
            command=self.forget_pwd,
            font=("times new roman", 10, "bold"),
            bg="#002B53",
            fg="white",
            bd=0,
        ).place(x=100, y=370, width=60)

    # ==================================================
    # REGISTER PAGE
    # ==================================================
    def open_register(self):
        # self.root.withdraw()   # hide login
        reg_win = Toplevel(self.root)
        Register(reg_win)

    # ==================================================
    # LOGIN LOGIC
    # ==================================================
    def login(self):
        if self.txtuser.get() == "" or self.txtpwd.get() == "":
            messagebox.showerror("Error", "All fields are required!")
            return

        # ---------- ADMIN ----------
        if self.txtuser.get() == "admin" and self.txtpwd.get() == "admin":
            messagebox.showinfo("Success", "Welcome Admin")
            self.open_main()
            return

        # ---------- DATABASE ----------
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root123",   # your corrected password
                database="face_recognizer",
            )
            cur = conn.cursor()
            cur.execute(
                "SELECT * FROM registration WHERE Email=%s AND Password=%s",
                (self.txtuser.get(), self.txtpwd.get()),
            )
            row = cur.fetchone()
            conn.close()

            if row is None:
                messagebox.showerror("Error", "Invalid Email or Password")
            else:
                messagebox.showinfo("Success", "Login Successful")
                self.open_main()

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    # ==================================================
    # OPEN MAIN PAGE (ONLY PLACE Tk IS USED AGAIN)
    # ==================================================
    def open_main(self):
        self.root.destroy()          # destroy login completely
        main_root = Tk()             # fresh Tk
        face_recognition_system(main_root)
        main_root.mainloop()

    # ==================================================
    def forget_pwd(self):
        messagebox.showinfo("Info", "Forget password feature not implemented yet")


# ======================================================
# RUN LOGIN
# ======================================================
if __name__ == "__main__":
    root = Tk()
    Login(root)
    root.mainloop()
