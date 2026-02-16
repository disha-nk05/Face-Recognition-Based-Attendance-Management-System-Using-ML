from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector


class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Register")
        self.root.state("zoomed")

        # ================= VARIABLES =================
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_cnum = StringVar()
        self.var_email = StringVar()
        self.var_ssq = StringVar()
        self.var_sa = StringVar()
        self.var_pwd = StringVar()
        self.var_cpwd = StringVar()
        self.var_check = IntVar()

        # ================= BACKGROUND =================
        self.bg = ImageTk.PhotoImage(
            file=r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\bgReg.jpg"
        )
        Label(self.root, image=self.bg).place(x=0, y=0, relwidth=1, relheight=1)

        frame = Frame(self.root, bg="#F2F2F2")
        frame.place(x=100, y=80, width=900, height=580)

        Label(
            frame,
            text="Registration",
            font=("times new roman", 30, "bold"),
            fg="#002B53",
            bg="#F2F2F2",
        ).place(x=350, y=130)

        # ================= LEFT COLUMN =================
        Label(frame, text="First Name:", font=("times new roman", 15, "bold"),
              fg="#002B53", bg="#F2F2F2").place(x=100, y=200)
        ttk.Entry(frame, textvariable=self.var_fname,
                  font=("times new roman", 15, "bold")).place(x=103, y=225, width=270)

        Label(frame, text="Last Name:", font=("times new roman", 15, "bold"),
              fg="#002B53", bg="#F2F2F2").place(x=100, y=270)
        ttk.Entry(frame, textvariable=self.var_lname,
                  font=("times new roman", 15, "bold")).place(x=103, y=295, width=270)

        Label(frame, text="Select Security Question:",
              font=("times new roman", 15, "bold"),
              fg="#002B53", bg="#F2F2F2").place(x=100, y=350)

        self.combo_security = ttk.Combobox(
            frame, textvariable=self.var_ssq,
            font=("times new roman", 15, "bold"), state="readonly"
        )
        self.combo_security["values"] = (
            "Select",
            "Your Date of Birth",
            "Your Nick Name",
            "Your Favorite Book",
        )
        self.combo_security.current(0)
        self.combo_security.place(x=103, y=375, width=270)

        Label(frame, text="Security Answer:",
              font=("times new roman", 15, "bold"),
              fg="#002B53", bg="#F2F2F2").place(x=100, y=420)
        ttk.Entry(frame, textvariable=self.var_sa,
                  font=("times new roman", 15, "bold")).place(x=103, y=445, width=270)

        # ================= RIGHT COLUMN =================
        Label(frame, text="Contact No:", font=("times new roman", 15, "bold"),
              fg="#002B53", bg="#F2F2F2").place(x=530, y=200)
        ttk.Entry(frame, textvariable=self.var_cnum,
                  font=("times new roman", 15, "bold")).place(x=533, y=225, width=270)

        Label(frame, text="Email:", font=("times new roman", 15, "bold"),
              fg="#002B53", bg="#F2F2F2").place(x=530, y=270)
        ttk.Entry(frame, textvariable=self.var_email,
                  font=("times new roman", 15, "bold")).place(x=533, y=295, width=270)

        Label(frame, text="Password:", font=("times new roman", 15, "bold"),
              fg="#002B53", bg="#F2F2F2").place(x=530, y=350)
        ttk.Entry(frame, textvariable=self.var_pwd,
                  font=("times new roman", 15, "bold"),
                  show="*").place(x=533, y=375, width=270)

        Label(frame, text="Confirm Password:", font=("times new roman", 15, "bold"),
              fg="#002B53", bg="#F2F2F2").place(x=530, y=420)
        ttk.Entry(frame, textvariable=self.var_cpwd,
                  font=("times new roman", 15, "bold"),
                  show="*").place(x=533, y=445, width=270)

        Checkbutton(
            frame,
            variable=self.var_check,
            text="I Agree the Terms & Conditions",
            font=("times new roman", 13, "bold"),
            fg="#002B53",
            bg="#F2F2F2",
        ).place(x=100, y=480)

        # ================= BUTTONS =================
        Button(
            frame, text="Register", command=self.reg,
            font=("times new roman", 15, "bold"),
            bg="#002B53", fg="white",
        ).place(x=103, y=510, width=270, height=35)

        Button(
            frame, text="Login", command=self.go_to_login,
            font=("times new roman", 15, "bold"),
            bg="#002B53", fg="white",
        ).place(x=533, y=510, width=270, height=35)

    # ================= REGISTER LOGIC =================
    def reg(self):
        if (
            self.var_fname.get() == "" or
            self.var_lname.get() == "" or
            self.var_cnum.get() == "" or
            self.var_email.get() == "" or
            self.var_ssq.get() == "Select" or
            self.var_sa.get() == "" or
            self.var_pwd.get() == "" or
            self.var_cpwd.get() == ""
        ):
            messagebox.showerror("Error", "All fields are required!")
            return

        if self.var_pwd.get() != self.var_cpwd.get():
            messagebox.showerror("Error", "Passwords do not match!")
            return

        if self.var_check.get() == 0:
            messagebox.showerror("Error", "Please accept terms & conditions!")
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root123",
                database="face_recognizer",
            )
            cur = conn.cursor()
            cur.execute(
                "SELECT * FROM registration WHERE Email=%s",
                (self.var_email.get(),),
            )

            if cur.fetchone():
                messagebox.showerror("Error", "User already exists!")
            else:
                cur.execute(
                    "INSERT INTO registration VALUES (%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_fname.get(),
                        self.var_lname.get(),
                        self.var_cnum.get(),
                        self.var_email.get(),
                        self.var_ssq.get(),
                        self.var_sa.get(),
                        self.var_pwd.get(),
                    ),
                )
                conn.commit()
                messagebox.showinfo("Success", "Registration successful!")

            conn.close()

        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    # ================= GO TO LOGIN =================
    def go_to_login(self):
        self.root.destroy()
        # from login import Login
        # login_root = Tk()            # ONLY Tk here
        # Login(login_root)
        # login_root.mainloop()
        


# ================= RUN =================
if __name__ == "__main__":
    root = Tk()
    Register(root)
    root.mainloop()
