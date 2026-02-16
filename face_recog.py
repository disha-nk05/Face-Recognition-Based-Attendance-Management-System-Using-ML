from tkinter import *
import tkinter.ttk as ttk
from PIL import Image, ImageTk
import cv2
import mysql.connector
from datetime import datetime
from time import strftime
import csv

class face_Reco:
    def __init__(self, root):
        self.root = root
        self.root.state("zoomed")  # Fixed geometry dimensions
        self.root.title("Face Recognition System Train Data")

        title_lbl = Label(self.root, text="Image Dataset Training", font=("times new roman", 35, "bold"), bg="black", fg="white")
        title_lbl.place(x=0, y=10, width=1530, height=60)

        imag3 = Image.open(r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\back_train.jpg")
        imag3 = imag3.resize((1530, 710), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(imag3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=70, width=1530, height=710)

        imag4 = Image.open(r"E:\MCA\Major Project\FACE-RECOGNITION-BASED-ATTENDANCE_SYSTEM-main\all image\train2.jpg")
        imag4 = imag4.resize((220, 220), Image.Resampling.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(imag4)

        b1 = Button(self.root, image=self.photoimg4, command=self.face_recogn, cursor="hand2")
        b1.place(x=1000, y=250, width=220, height=220)

        b1_1 = Button(self.root, text="Face Detect", cursor="hand2", command=self.face_recogn, font=("times new romain", 15, "bold"), bg="white", fg="black")
        b1_1.place(x=1000, y=450, width=220, height=40)

    #=====================Attendance===================

    def mark_attendance(self,i,r,n,d):
        with open("attendance.csv","r+",newline="\n") as f:
            myDatalist=f.readlines()
            name_list=[]
            for line in myDatalist:
                entry=line.split((","))
                name_list.append(entry[0])

            if((i not in name_list))and ((i not in name_list)) and ((n not in name_list)) and ((d not in name_list)):
                now=datetime.now()
                d1=now.strftime("%d/%m/%Y")
                dtString=now.strftime("%H:%M:%S")
                f.writelines(f"\n{i},{r}, {n}, {d}, {dtString}, {d1}, Present")
    def face_recogn(self):

     faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
     clf = cv2.face.LBPHFaceRecognizer_create()
     clf.read("classifier.xml")

     # Open DB connection once
     conn = mysql.connector.connect(host="localhost", username="root", password="root123", database="face_recognizer")
     cursor = conn.cursor()

     video_capture = cv2.VideoCapture(0, cv2.CAP_DSHOW)

     while True:
        ret, img = video_capture.read()
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = faceCascade.detectMultiScale(gray, 1.1, 10)

        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)

            id, predict = clf.predict(gray[y:y+h, x:x+w])
            confidence = int((100 * (1 - predict / 300)))

            cursor.execute("SELECT student_id, student_Name, Roll_No, Department FROM student WHERE student_id=%s", (str(id),))
            result = cursor.fetchone()

            if result and confidence > 77:
                i, n, r, d = result

                cv2.putText(img, f"ID: {i}", (x, y-75), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)
                cv2.putText(img, f"Roll: {r}", (x, y-55), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)
                cv2.putText(img, f"Name: {n}", (x, y-35), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)
                cv2.putText(img, f"Dept: {d}", (x, y-15), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

                self.mark_attendance(i, r, n, d)

            else:
                cv2.rectangle(img, (x, y), (x+w, y+h), (0, 0, 255), 3)
                cv2.putText(img, "Unknown", (x, y-5), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)

        cv2.imshow("Face Recognition", img)

        if cv2.waitKey(1) == 13:
            break

     video_capture.release()
     cv2.destroyAllWindows()
     conn.close()

if __name__ == "__main__":
    root = Tk()
    obj = face_Reco(root)
    root.mainloop()
