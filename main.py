from tkinter import *
from PIL import Image, ImageTk
import os
import tkinter.messagebox as mb

from student import Student
from train import Train
from face_recog import face_Reco
from attendances import attendance
from Developer import Developer


class face_recognition_system:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Recognition System")
        self.root.state("zoomed")
        self.root.bind("<Escape>", lambda e: self.root.state("normal"))
        self.root.after(10, self.build_ui)

    def build_ui(self):

        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # ================= BACKGROUND =================
        bg = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\bg11.jpeg"
        ).resize((screen_width, screen_height), Image.Resampling.LANCZOS)

        self.bg = ImageTk.PhotoImage(bg)

        bg_label = Label(self.root, image=self.bg)
        bg_label.place(relwidth=1, relheight=1)

        # ================= TITLE =================
        title = Label(
            bg_label,
            text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE",
            font=("times new roman", 30, "bold"),
            bg="white",
            fg="black",
        )
        title.pack(pady=30)

        # ================= DASHBOARD =================
        dashboard = Frame(bg_label, bg="#f2f2f2")
        dashboard.place(relx=0.5, rely=0.60, anchor="center")

        # ================= BUTTON IMAGES =================

        # Default image
        btn_img = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\button.jpg"
        ).resize((150, 150), Image.Resampling.LANCZOS)
        self.btn_img = ImageTk.PhotoImage(btn_img)

        # Student image
        student_img = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\students.jpg"
        ).resize((150, 150), Image.Resampling.LANCZOS)
        self.student_img = ImageTk.PhotoImage(student_img)

        # Face Detector image
        face_img = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\Face.png"
        ).resize((150, 150), Image.Resampling.LANCZOS)
        self.face_img = ImageTk.PhotoImage(face_img)

        # Attendance image
        attendance_img = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\att.jpg"
        ).resize((150, 150), Image.Resampling.LANCZOS)
        self.attendance_img = ImageTk.PhotoImage(attendance_img)

        # Train image
        train_img = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\buttom1.jpg"
        ).resize((150, 150), Image.Resampling.LANCZOS)
        self.train_img = ImageTk.PhotoImage(train_img)

        # Help Center image (UPDATED)
        help_img = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\hlp.jpg"
        ).resize((150, 150), Image.Resampling.LANCZOS)
        self.help_img = ImageTk.PhotoImage(help_img)

        # Logout image
        logout_img = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\std1.jpg"
        ).resize((150, 150), Image.Resampling.LANCZOS)
        self.logout_img = ImageTk.PhotoImage(logout_img)

        buttons = [
            ("Student Details", self.open_student),
            ("Face Detector", self.open_face),
            ("Attendance", self.open_attendance),
            ("Developer", self.open_developer),
            ("Photos", self.open_images),
            ("Train Data", self.open_train),
            ("Help Center", self.help_center),
            ("Logout", self.logout),
        ]

        row = 0
        col = 0

        for text, cmd in buttons:
            card = Frame(dashboard, bg="#f2f2f2")
            card.grid(row=row, column=col, padx=50, pady=25)

            # Select image based on button
            if text == "Student Details":
                img_to_use = self.student_img
            elif text == "Face Detector":
                img_to_use = self.face_img
            elif text == "Attendance":
                img_to_use = self.attendance_img
            elif text == "Train Data":
                img_to_use = self.train_img
            elif text == "Logout":
                img_to_use = self.logout_img
            elif text == "Help Center":
                img_to_use = self.help_img
            else:
                img_to_use = self.btn_img

            img_btn = Button(
                card,
                image=img_to_use,
                command=cmd,
                bd=0,
                cursor="hand2",
            )
            img_btn.pack()

            txt_btn = Button(
                card,
                text=text,
                command=cmd,
                font=("times new roman", 12, "bold"),
                bg="#f2f2f2",
                fg="black",
                bd=0,
                cursor="hand2",
            )
            txt_btn.pack(pady=6)

            col += 1
            if col == 4:
                col = 0
                row += 1

    # ================= FUNCTIONS =================
    def open_student(self):
        Student(Toplevel(self.root))

    def open_train(self):
        Train(Toplevel(self.root))

    def open_face(self):
        face_Reco(Toplevel(self.root))

    def open_attendance(self):
        attendance(Toplevel(self.root))

    def open_developer(self):
        Developer(Toplevel(self.root))

    def open_images(self):
        path = r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\data"
        if os.path.exists(path):
            os.startfile(path)
        else:
            mb.showerror("Error", "Image folder not found")

    def help_center(self):
        mb.showinfo("Help", "Contact Admin for assistance")

    def logout(self):
        self.root.destroy()
        import login
        root = Tk()
        login.Login(root)
        root.mainloop()


if __name__ == "__main__":
    root = Tk()
    face_recognition_system(root)
    root.mainloop()
