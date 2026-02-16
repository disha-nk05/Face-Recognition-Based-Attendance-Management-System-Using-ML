from tkinter import *
import tkinter.ttk as ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2


class Student:
    def __init__(self, root):
        self.root = root
        self.root.state("zoomed")
        self.root.title("Face Recognition System")

        # ================= VARIABLES =================
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_section = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_Phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()

        # ================= BACKGROUND =================
        imag3 = Image.open(
            r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\bg11.jpeg"
        )
        imag3 = imag3.resize((1530, 790), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(imag3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=0, width=1530, height=790)

        title_lbl = Label(
            bg_img,
            text="Student Details",
            font=("times new roman", 35, "bold"),
            bg="black",
            fg="white",
        )
        title_lbl.place(x=0, y=5, width=1530, height=45)

        # ================= MAIN FRAME =================
        main_frame = Frame(bg_img, bd=2)
        main_frame.place(x=5, y=60, width=1510, height=700)

        # ================= LEFT FRAME =================
        left_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Student Details",
            font=("times new roman", 12, "bold"),
        )
        left_frame.place(x=25, y=10, width=720, height=650)

        # ================= COURSE INFO =================
        current_course_frame = LabelFrame(
            left_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Current Course Information",
            font=("times new roman", 12, "bold"),
        )
        current_course_frame.place(x=2, y=10, width=712, height=130)

        # Department
        Label(current_course_frame, text="Department", bg="white").grid(row=0, column=0, padx=10)
        dep_combo = ttk.Combobox(current_course_frame, textvariable=self.var_dep, state="readonly")
        dep_combo["values"] = ("select Department", "Computer science", "IT", "Civil", "Mechanical", "Data science")
        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=5, pady=5)

        # Course
        Label(current_course_frame, text="Course", bg="white").grid(row=0, column=2, padx=10)
        course_combo = ttk.Combobox(current_course_frame, textvariable=self.var_course, state="readonly")
        course_combo["values"] = ("select Course", "AI & ML", "Data Science", "IOT")
        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=5, pady=5)

        # ================= STUDENT INFO =================
        class_student_frame = LabelFrame(
            left_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Student Class Information",
            font=("times new roman", 12, "bold"),
        )
        class_student_frame.place(x=2, y=150, width=712, height=450)

        Label(class_student_frame, text="Unique ID:", bg="white").grid(row=0, column=0, padx=10, pady=5)
        ttk.Entry(class_student_frame, textvariable=self.var_std_id).grid(row=0, column=1)

        Label(class_student_frame, text="Student Name:", bg="white").grid(row=0, column=2, padx=10)
        ttk.Entry(class_student_frame, textvariable=self.var_std_name).grid(row=0, column=3)

        Label(class_student_frame, text="Roll No:", bg="white").grid(row=1, column=0, padx=10)
        ttk.Entry(class_student_frame, textvariable=self.var_roll).grid(row=1, column=1)

        Label(class_student_frame, text="Phone:", bg="white").grid(row=1, column=2, padx=10)
        ttk.Entry(class_student_frame, textvariable=self.var_Phone).grid(row=1, column=3)

        self.var_radio1 = StringVar()
        ttk.Radiobutton(class_student_frame, variable=self.var_radio1, text="Take Photo Sample", value="Yes").grid(row=2, column=0)
        ttk.Radiobutton(class_student_frame, variable=self.var_radio1, text="No Photo Sample", value="No").grid(row=2, column=1)

        Button(class_student_frame, text="Save", command=self.add_data, bg="blue", fg="white").grid(row=3, column=0, pady=10)
        Button(class_student_frame, text="Reset", command=self.reset_data, bg="blue", fg="white").grid(row=3, column=1)

        Button(
            class_student_frame,
            text="Take Photo Sample",
            command=self.generate_dataset,
            bg="green",
            fg="white",
        ).grid(row=4, column=0, columnspan=2, pady=10)

    # ================= SAVE DATA =================
    def add_data(self):
        if self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
            return

        conn = mysql.connector.connect(
            host="localhost", user="root", password="root123", database="face_recognizer"
        )
        cursor = conn.cursor()

        cursor.execute("""INSERT INTO student 
        (student_id, student_Name, Roll_No, Phone, Department, Course, Photo)
        VALUES (%s,%s,%s,%s,%s,%s,%s)""", (
            self.var_std_id.get(),
            self.var_std_name.get(),
            self.var_roll.get(),
            self.var_Phone.get(),
            self.var_dep.get(),
            self.var_course.get(),
            self.var_radio1.get()
        ))


        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Student added successfully", parent=self.root)

    # ================= RESET =================
    def reset_data(self):
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_roll.set("")
        self.var_Phone.set("")
        self.var_radio1.set("")

    # ================= GENERATE DATASET =================
    def generate_dataset(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Student ID required", parent=self.root)
            return

        face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

        def face_cropped(img):
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_classifier.detectMultiScale(gray, 1.3, 5)
            for (x, y, w, h) in faces:
                return img[y:y+h, x:x+w]

        cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
        img_id = 0

        while True:
            ret, frame = cap.read()
            if face_cropped(frame) is not None:
                img_id += 1
                face = cv2.resize(face_cropped(frame), (450, 450))
                face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                file_name_path = f"data/user.{self.var_std_id.get()}.{img_id}.jpg"
                cv2.imwrite(file_name_path, face)
                cv2.imshow("Cropped Face", face)

            if cv2.waitKey(1) == 13 or img_id == 50:
                break
         
        cap.release()
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Photo samples generated successfully")


if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()
