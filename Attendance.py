from tkinter import *
from tkinter import ttk, messagebox

import customtkinter
import mysql.connector
from customtkinter import *
from PIL import Image, ImageTk
import csv
import os 
from tkinter import filedialog

from backend.api import fetch_data_att

# color
# green = #31dd4e
# red = (#ee4029)
mydata = []

class attendance:
    def __init__(self, master):
        self.master = master
        self.master.geometry("1330x695+0+0")
        self.master.title("AppAssidu")
        self.master.resizable(False, False)
        self.master.iconbitmap("assets/logo1.ico")
        #self.master.config(bg="#004")

        self.att_id = StringVar()
        self.id = StringVar()
        self.nom = StringVar()
        self.dep = StringVar()
        self.date = StringVar()
        self.entry = StringVar()
        self.exit = StringVar()
        self.time = StringVar()

        bg = Image.open("assets/background.png")
        #bg = bg.resize((1330, 100))
        self.bg = CTkImage(bg, size=(1330, 100))

        bg_img = CTkLabel(self.master, image=self.bg, width=1330, height=100, text=None)
        bg_img.place(x=0, y=0)

        """bar_label = Label(bg_img, bg="white")
        bar_label.place(x=0, y=90, width=1330, height=50)"""

        # title
        title_label = CTkLabel(self.master, text="GESTION D'ASSIDUITE",
                               font=("times new roman", 35, "bold"), text_color="#31dd4e", width=1330, height=50)
        title_label.place(x=0, y=100)

        ret = Image.open("assets/annuler.png")
        #ret = ret.resize((50, 45))
        self.btn = CTkImage(ret, size=(50, 45))
        returnbtn = CTkButton(title_label, command=self.back, image=self.btn, width=50, height=45
                              , bg_color="transparent", fg_color="transparent", text=None, hover=False)
        returnbtn.place(x=10, y=0)

        # frame
        main_frame = CTkFrame(self.master, width=1330, height=450)
        main_frame.place(x=0, y=155)

        # image left
        leftimg = Image.open("assets/attendance.png")
        #leftimg = leftimg.resize((120, 400))
        self.img = CTkImage(leftimg, size=(120, 400))
        frame_img = CTkLabel(main_frame, image=self.img, width=120, height=400, text=None)
        frame_img.place(x=0, y=30)

        # right info
        frame = CTkFrame(main_frame, width=1150, height=380)
        frame.place(x=150, y=50)

        # search bar
        """search_label = Label(main_frame, bd=2, bg="#004", text="Rechercher par:", font=("times new roman", 12),
                             fg="white")
        search_label.grid(column=0, row=0, padx=150)"""

        self.search = CTkOptionMenu(frame, values=["rechercher par", "nom", "departement", "prenom"],
                               dropdown_fg_color="black", dropdown_text_color="white")
        self.search.place(x=10, y=10)

        """search_combo = ttk.Combobox(main_frame, font=("times new roman", 13, "bold"), state="readonly")
        search_combo["values"] = ("selectionner", "tout", "nom", "prenom", "id", "téléphone")
        search_combo.current(0)
        search_combo.grid(row=0, column=1)"""

        self.search_entry = CTkEntry(frame, width=200, font=("times new roman", 13, "bold"))
        self.search_entry.place(x=200, y=10)

        self.search_btn = CTkButton(frame, text="Rechercher", width=17, font=("times new roman", 13, "bold"), cursor="hand2")
        self.search_btn.place(x=450, y=10)

        # table
        table_frame = Frame(frame)
        table_frame.place(y=60, x=80, width=1000, height=300)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.att_table = ttk.Treeview(table_frame, columns=(
            "attendanceid", "userid", "nom", "prenom", "dep", "date", "entry_hours", "exit_hours","time_working"), xscrollcommand=scroll_x.set,
                                        yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.att_table.xview)
        scroll_y.config(command=self.att_table.yview)

        self.att_table.heading("attendanceid", text="Ass_Id")
        self.att_table.heading("userid", text="ID")
        self.att_table.heading("nom", text="Nom")
        self.att_table.heading("prenom", text="Prenom")
        self.att_table.heading("dep", text="Département")
        self.att_table.heading("date", text="Date")
        self.att_table.heading("entry_hours", text="Entrée à")
        self.att_table.heading("exit_hours", text="Sortie à")
        self.att_table.heading("time_working", text="heures totals")
        self.att_table["show"] = "headings"

        self.att_table.column("attendanceid", width=50)
        self.att_table.column("userid", width=50)
        self.att_table.column("nom", width=100)
        self.att_table.column("prenom", width=100)
        self.att_table.column("dep", width=100)
        self.att_table.column("date", width=150)
        self.att_table.column("entry_hours", width=150)
        self.att_table.column("exit_hours", width=150)
        self.att_table.column("time_working", width=150)
        

        self.att_table.pack(fill=BOTH, expand=1)
        self.att_table.bind('<ButtonRelease>', self.get_cursor_focus)
        fetch_data_att(self.att_table)

        export_btn = CTkButton(self.master, text="Exporter", command=self.export_data,
                            font=("times new roman", 13, "bold"), width=250, height=40)
        export_btn.place(x=600, y=620)

    def search_attendance(self):
        keywords = self.search_entry.get().lower()
        resultats = self.search_employees_by_keyword(keywords)
        self.update_table(resultats)

    def search_employees_by_keyword(self, key):
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()

        if self.search.get() == "nom":
            cursor.execute("select * from hor_view where nom like %s", (f"%{key}%",))
            resultat = cursor.fetchall()
            print(resultat)
            return resultat
        elif self.search.get() == "departement":
            cursor.execute("select * from hor_view where dep like %s", (f"%{key}%",))
            resultat = cursor.fetchall()
            print(resultat)
            return resultat
        elif self.search.get() == "prenom":
            cursor.execute("select * from hor_view where prenom like %s", (f"%{key}%",))
            resultat = cursor.fetchall()
            print(resultat)
            return resultat
        else:
            messagebox.showerror("Erreur", "Impossible de lancer la recherche", parent=self.master)
            fetch_data_att(self.att_table)
        return None

    def update_table(self, res):
        if len(res) != 0:
            self.att_table.delete(*self.att_table.get_children())
            for i in res:
                self.att_table.insert("", END, values=i)
        else:
            messagebox.showerror("Erreur", "Aucune donnée trouvé", parent=self.master)

    def get_cursor_focus(self, event=""):
        cursor_focus = self.att_table.focus()
        content = self.att_table.item(cursor_focus)
        res = content["values"]

        self.att_id.set(res[0])
        self.id.set(res[1])
        self.nom.set(res[2])
        self.dep.set(res[3])
        self.date.set(res[4])
        self.entry.set(res[5])
        self.exit.set(res[6])
        self.time.set(res[7])

    def export_data(self):
        try:
            mydata = fetch_data_att(self.att_table)
            if len(mydata)<1:
                messagebox.showerror("Pas de données", "AUCUNE DONNEE TROUVEE POUR EXPORTER", parent=self.master)
                return False
            file= filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Exporter données", filetypes=(("CSV File", "*csv"),("All File","*.*")),parent=self.master)
            with open(file, "w", newline="") as myfile:
                expo = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    expo.writerow(i)
                messagebox.showinfo("Données exportées", "Vos données ont été exportées vers "+os.path.basename(file)+" avec succès", parent=self.master)
        except Exception as ex:
            messagebox.showerror("Erreur", f"{str(ex)}", parent=self.master)

    
    def back(self):
        self.master.destroy()



if __name__ == "__main__":
    root = CTk()
    obj = attendance(root)

    mode = "dark"

    def change_theme():
        global mode
        if mode == "dark":
            customtkinter.set_appearance_mode("light")
            mode = "light"
        else:
            customtkinter.set_appearance_mode("dark")
            mode = "dark"


    switch = CTkSwitch(root, cursor="hand2", text="thème", command=change_theme)

    switch.place(x=1200, y=100)

    root.mainloop()
