from tkinter import *
import tkinter.ttk as ttk
from PIL import Image, ImageTk
from tkinter import messagebox, filedialog
import os
import csv

mydata = []


class attendance:
    def __init__(self, root):
        self.root = root
        self.root.state("zoomed")
        self.root.title("Attendance System")

        # ================= VARIABLES =================
        self.var_std_id = StringVar()
        self.var_roll = StringVar()
        self.var_std_name = StringVar()
        self.var_dep = StringVar()
        self.var_time = StringVar()
        self.var_date = StringVar()
        self.var_attend = StringVar()

        # ================= BACKGROUND =================
        imag3 = Image.open(r"all image\bg11.jpeg")
        imag3 = imag3.resize((1530, 790), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(imag3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=0, width=1366, height=768)

        title_lbl = Label(
            bg_img,
            text="Attendance Management",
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
            text="Attendance Details",
            font=("times new roman", 12, "bold"),
        )
        left_frame.place(x=25, y=10, width=720, height=650)

        form_frame = LabelFrame(
            left_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Student Information",
            font=("times new roman", 12, "bold"),
        )
        form_frame.place(x=10, y=10, width=690, height=350)

        # ================= FORM FIELDS =================
        Label(form_frame, text="Unique ID:", bg="white").grid(row=0, column=0, padx=10, pady=5, sticky=W)
        ttk.Entry(form_frame, textvariable=self.var_std_id).grid(row=0, column=1)

        Label(form_frame, text="Student Name:", bg="white").grid(row=0, column=2, padx=10)
        ttk.Entry(form_frame, textvariable=self.var_std_name).grid(row=0, column=3)

        Label(form_frame, text="Roll No:", bg="white").grid(row=1, column=0, padx=10)
        ttk.Entry(form_frame, textvariable=self.var_roll).grid(row=1, column=1)

        Label(form_frame, text="Department:", bg="white").grid(row=1, column=2, padx=10)
        ttk.Entry(form_frame, textvariable=self.var_dep).grid(row=1, column=3)

        Label(form_frame, text="Date:", bg="white").grid(row=2, column=0, padx=10)
        ttk.Entry(form_frame, textvariable=self.var_date).grid(row=2, column=1)

        Label(form_frame, text="Time:", bg="white").grid(row=2, column=2, padx=10)
        ttk.Entry(form_frame, textvariable=self.var_time).grid(row=2, column=3)

        Label(form_frame, text="Attendance:", bg="white").grid(row=3, column=0, padx=10)
        attend_combo = ttk.Combobox(
            form_frame,
            textvariable=self.var_attend,
            state="readonly",
            values=("Present", "Absent"),
        )
        attend_combo.grid(row=3, column=1)

        # ================= BUTTON FRAME =================
        btn_frame = Frame(form_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=0, y=200, width=680, height=40)

        Button(btn_frame, text="Import CSV", command=self.importCsv, bg="blue", fg="white").grid(row=0, column=0, padx=5)
        Button(btn_frame, text="Export CSV", command=self.exportCsv, bg="blue", fg="white").grid(row=0, column=1, padx=5)
        Button(btn_frame, text="Update", command=self.update_data, bg="blue", fg="white").grid(row=0, column=2, padx=5)
        Button(btn_frame, text="Delete", command=self.delete_data, bg="blue", fg="white").grid(row=0, column=3, padx=5)
        Button(btn_frame, text="Reset", command=self.reset_data, bg="blue", fg="white").grid(row=0, column=4, padx=5)

        # ================= RIGHT FRAME =================
        right_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Attendance Records",
            font=("times new roman", 12, "bold"),
        )
        right_frame.place(x=755, y=10, width=720, height=650)

        table_frame = Frame(right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=5, y=5, width=700, height=600)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.student_table = ttk.Treeview(
            table_frame,
            columns=("id", "roll", "name", "department", "date", "time", "attendance"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        headings = ("ID", "Roll", "Name", "Department", "Date", "Time", "Attendance")
        cols = ("id", "roll", "name", "department", "date", "time", "attendance")

        for col, head in zip(cols, headings):
            self.student_table.heading(col, text=head)
            self.student_table.column(col, width=100)

        self.student_table["show"] = "headings"
        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor_right)

    # ================= IMPORT CSV =================
    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Open CSV",
            filetypes=(("CSV File", "*.csv"),),
            parent=self.root,
        )
        if fln:
            with open(fln) as myfile:
                csvread = csv.reader(myfile, delimiter=",")
                for i in csvread:
                    mydata.append(i)
            self.fetchData(mydata)

    # ================= EXPORT CSV =================
    def exportCsv(self):
        if len(mydata) < 1:
            messagebox.showerror("Error", "No Data Found!", parent=self.root)
            return

        fln = filedialog.asksaveasfilename(
            initialdir=os.getcwd(),
            title="Save CSV",
            filetypes=(("CSV File", "*.csv"),),
            parent=self.root,
        )
        if fln:
            with open(fln, mode="w", newline="") as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
            messagebox.showinfo("Success", "Export Data Successfully!")

    # ================= FETCH DATA =================
    def fetchData(self, rows):
        self.student_table.delete(*self.student_table.get_children())
        for i in rows:
            self.student_table.insert("", END, values=i)

    # ================= CURSOR SELECT =================
    def get_cursor_right(self, event=""):
        cursor_focus = self.student_table.focus()
        if cursor_focus:
            content = self.student_table.item(cursor_focus)
            data = content["values"]
            if data:
                self.var_std_id.set(data[0])
                self.var_roll.set(data[1])
                self.var_std_name.set(data[2])
                self.var_dep.set(data[3])
                self.var_date.set(data[4])
                self.var_time.set(data[5])
                self.var_attend.set(data[6])

    # ================= RESET =================
    def reset_data(self):
        self.var_std_id.set("")
        self.var_roll.set("")
        self.var_std_name.set("")
        self.var_dep.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_attend.set("")

    # ================= UPDATE =================
    def update_data(self):
      global mydata

      if self.var_std_id.get() == "":
          messagebox.showerror("Error", "Select a record first!")
          return

      found = False
      for i in range(len(mydata)):
          if mydata[i][0] == self.var_std_id.get():
            mydata[i] = [
                self.var_std_id.get(),
                self.var_roll.get(),
                self.var_std_name.get(),
                self.var_dep.get(),
                self.var_date.get(),
                self.var_time.get(),
                self.var_attend.get()
            ]
            found = True
            break

      if found:
          self.fetchData(mydata)

          with open("attendance.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(mydata)

          messagebox.showinfo("Success", "Updated Successfully!")
      else:
        messagebox.showerror("Error", "Record not found!")



    # ================= DELETE =================
    def delete_data(self):
        global mydata

        if self.var_std_id.get() == "":
           messagebox.showerror("Error", "Select a record first!")
           return

        mydata = [row for row in mydata if row[0] != self.var_std_id.get()]

        self.fetchData(mydata)

        with open("attendance.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(mydata)

    # messagebox.showinfo("Success", "Deleted Successfully!")



if __name__ == "__main__":
    root = Tk()
    obj = attendance(root)
    root.mainloop()
