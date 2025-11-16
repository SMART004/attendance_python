from datetime import datetime
from tkinter import *
from tkinter import messagebox, simpledialog

import mysql.connector
from PIL import Image, ImageTk
import customtkinter
from customtkinter import *

from Absences import Absences
from Staff import Staff
from Attendance import attendance
from Holidays import Holidays


# color
# blue=(#361d8f,#004, #59888b)
# green = (#169e75, #32bd93, #31f752, #31dd4e)
# red = (#ee4029)
# gray = #a8a4a4
# black = #141211
# orange = #d6802f

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("blue")

mode = "light"


def change_theme():
    global mode
    if mode == "dark":
        customtkinter.set_appearance_mode("light")
        mode = "light"
    else:
        customtkinter.set_appearance_mode("dark")
        mode = "dark"


class Workspacemanager1:
    def __init__(self, master, data):
        self.data = data
        self.master = master
        self.master.geometry("1330x695+0+0")
        self.master.title("ChronoMaster")
        self.master.resizable(False, False)
        self.master.iconbitmap("assets/logo1.ico")

        self.hour_in = StringVar()
        self.hour_out = StringVar()
        self.min_in = StringVar()
        self.min_out = StringVar()
        self.nb_late = StringVar()
        self.clock_in = StringVar()
        self.clock_out = StringVar()

        self.id = StringVar()
        self.nom = StringVar()
        self.prenom = StringVar()
        self.email = StringVar()
        self.phone = StringVar()
        self.dep = StringVar()
        self.pwd = StringVar()

        self.id.set(self.data[0])
        self.nom.set(self.data[1])
        self.prenom.set(self.data[2])
        self.email.set(self.data[3])
        self.phone.set(self.data[4])
        self.dep.set(self.data[7])

        bg = Image.open("assets/background.png")
        self.bg = CTkImage(bg, size=(1330, 100))

        bg_img = CTkLabel(self.master, image=self.bg, width=1330, height=100, text=None)
        bg_img.place(x=0, y=0)

        # title
        frame = CTkFrame(self.master, width=1330, height=50)
        frame.place(x=0, y=100)
        title_label = CTkLabel(frame, text="SYSTEME",
                               font=("Roboto", 35, "bold"), text_color="#31dd4e", width=1330, height=50)
        title_label.place(x=0, y=0)

        checkUser = Image.open("assets/check.png")
        self.btn = CTkImage(checkUser, size=(50, 45))
        checkUserbtn = CTkLabel(title_label, image=self.btn, width=50, height=45
                              , bg_color="transparent", fg_color="transparent", text=None)
        checkUserbtn.place(x=10, y=0)

        switch = CTkSwitch(title_label, cursor="hand2", text="Thème", command=change_theme)
        switch.place(x=1200, y=5)

        # profil btn
        profil = Image.open("assets/user (2).png")
        self.img = CTkImage(profil, size=(130, 130))

        profil_btn = CTkButton(self.master, image=self.img, text="Profile",
                               border_width=0, cursor="hand2", width=130, height=130, compound="top", command=self.profile,
                               font=("times new roman", 20, "bold"),)
        profil_btn.place(x=220, y=200)

        # attendnce btn
        att = Image.open("assets/attendance.png")
        self.img3 = CTkImage(att, size=(130, 130))

        att_btn = CTkButton(self.master, image=self.img3, text="Horaires", cursor="hand2",
                                width=130, height=130, compound="top", command=self.attendance,
                               font=("times new roman", 20, "bold"))
        att_btn.place(x=600, y=200)

        # holidays btn
        holy = Image.open("assets/OIP (4).jfif")
        self.img5 = CTkImage(holy, size=(130, 130))

        holy_btn = CTkButton(self.master, image=self.img5, text="Gestion des Congés", cursor="hand2", command=self.holidays,
                               font=("times new roman", 20, "bold"), width=130, height=130, compound="top")
        holy_btn.place(x=1000, y=200)

        # group btn
        group = Image.open("assets/group.png")
        self.img6 = CTkImage(group, size=(130, 130))

        group_btn = CTkButton(self.master, image=self.img6, text="Equipe", cursor="hand2", width=130, height=130,
                              font=("times new roman", 20, "bold"), compound="top", command=self.staff)
        group_btn.place(x=220, y=450)

        # getAbsence btn
        absence = Image.open("assets/OIP (2).jfif")
        self.img2 = CTkImage(absence, size=(130, 130))

        groupabsence_btn = CTkButton(self.master, image=self.img2, text="Gestion Absences", compound="top",
                                   font=("times new roman", 20, "bold"), command=self.absences_view, cursor="hand2",
                                   width=130, height=130)
        groupabsence_btn.place(x=600, y=450)


        # rules btn
        rules = Image.open("assets/polices.png")
        self.img5 = CTkImage(rules, size=(130, 130))

        rules_btn = CTkButton(self.master, image=self.img5, text="Politique d'assiduité",font=("times new roman", 20, "bold"),
                              command=self.defineRule, compound="top",
                          cursor="hand2", width=110, height=110)
        rules_btn.place(x=1000, y=450)


        #footer
        foot_label = CTkLabel(self.master, text="POWERED BY SMA 2024.", text_color="#31dd4e", font=("times new roman", 10, "bold"),
                              fg_color="#141211", bg_color="#31dd4e", width=1330, height=50)
        foot_label.place(x=0, y=650)

    def holidays(self):
        self.new_window = CTkToplevel(self.master)
        self.app = Holidays(self.new_window)

    def absences_view(self):
        self.new_window = CTkToplevel(self.master)
        self.app = Absences(self.new_window)

    def profile(self):
        self.root = CTkToplevel()
        self.root.geometry("620x500+350+140")
        self.root.overrideredirect(True)
        self.root.configure(fg_color="gray")

        pro = Image.open("assets/user (1).png")
        self.profil = CTkImage(pro, size=(230, 350))

        info = CTkLabel(self.root, image=self.profil, width=230, height=350, text=None)
        info.place(x=0, y=10)

        frame1 = CTkFrame(self.root, fg_color="#cacaca", width=390, height=500)
        frame1.place(x=240, y=0)

        close = CTkButton(frame1, command=self.root.destroy, cursor="hand2",
                          text="X", font=("times new roman", 20, "bold"), text_color="red", fg_color="transparent",
                          hover=False)
        close.place(x=295, y=10)

        firstname = CTkEntry(frame1, textvariable=self.nom, width=250, corner_radius=50, state="disabled")
        firstname.place(x=70, y=50)

        lastname = CTkEntry(frame1, textvariable=self.prenom, width=250, corner_radius=50, state="disabled")
        lastname.place(x=70, y=100)

        email = CTkEntry(frame1, textvariable=self.email, width=250, corner_radius=50, state="disabled")
        email.place(x=70, y=150)

        phone = CTkEntry(frame1, textvariable=self.phone, width=250, corner_radius=50, state="disabled")
        phone.place(x=70, y=200)

        department = CTkEntry(frame1, textvariable=self.dep, width=250, corner_radius=50, state="disabled")
        department.place(x=70, y=250)

        btn = CTkButton(frame1, command=self.modify_pwd, cursor="hand2",
                        text="modifier mot de passe", font=("times new roman", 14, "bold"), width=250, height=40)
        btn.place(x=70, y=350)

    def modify_pwd(self):
        try:
            new_password = simpledialog.askstring("Changer le mot de passe",
                                                  "Veuillez entrer votre nouveau mot de passe: ", show="*")

            print(len(new_password))

            if len(new_password) > 8:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
                cursor = conn.cursor()
                cursor.execute("update employe set password=%s where id=%s",
                               (new_password, self.id.get()))

                messagebox.showinfo("Succès", f"Nouveau mot de passe enregistré", parent=self.master)
                conn.commit()
                conn.close()
            else:
                messagebox.showerror("Error", f"Nouveau mot de passe trop court ou ne contient pas de chiffre",
                                     parent=self.master)

        except Exception as ex:
            messagebox.showerror("Erreur", f"{str(ex)}", parent=self.master)

    def attendance(self):
        self.new_window = CTkToplevel(self.master)
        self.app = attendance(self.new_window)

    def staff(self):
        self.new_window = CTkToplevel(self.master)
        self.app = Staff(self.new_window)


    def defineRule(self):
        self.root = CTkToplevel()
        self.root.geometry("620x300+350+140")
        self.root.overrideredirect(True)
        self.root.configure(fg_color="#cacaca")

        self.hour_in.set("06")
        self.min_in.set("0")
        self.hour_out.set("16")
        self.min_out.set("0")
        self.nb_late.set("03")

        title = CTkLabel(self.root, text="Définition des règles d'assiduité", text_color="white", font=("times new roman", 20, "bold"))
        title.place(x=100, y=20)

        entry_label = CTkLabel(self.root, text="Heure d'arrivée:", text_color="white",font=("times new roman", 15, "bold"))
        entry_label.place(x=120, y=80)

        List = []
        for i in range(31):
            List.append(f"{i}")

        entry_hour_combo = CTkOptionMenu(self.root,
                                         values=["06", "07", "08", "09", "10"], variable=self.hour_in,
                                         dropdown_fg_color="black", dropdown_text_color="white", width=50)
        entry_hour_combo.place(x=240, y=80)

        entry_min_combo = CTkOptionMenu(self.root, values=List, variable=self.min_in,
                                        dropdown_fg_color="black", dropdown_text_color="white", width=50)
        entry_min_combo.place(x=305, y=80)

        late_label = CTkLabel(self.root, text="Nombre limite de retards:", text_color="white",font=("times new roman", 15, "bold"))
        late_label.place(x=120, y=150)

        late_combo = CTkOptionMenu(self.root,
                                   values=["03", "04", "05", "06", "07", "08", "09", "10"], variable= self.nb_late,
                                   dropdown_fg_color="black", dropdown_text_color="white", width=50)
        late_combo.place(x=300, y=150)

        save_btn = CTkButton(self.root, command=self.enregistrer, text="Enregistrer",
                             font=("times new roman", 13, "bold"), width=150)
        save_btn.place(x=150, y=270)
        back_btn = CTkButton(self.root, text="Annuler", command=self.root.destroy,
                             font=("times new roman", 13, "bold"), fg_color="red", hover=False, width=150)
        back_btn.place(x=330, y=270)

    def enregistrer(self):
        clock_in = f"{self.hour_in.get()}:{self.min_in.get()}:00"
        self.clock_in.set(clock_in)

        nb_late = self.nb_late.get()

        with open("politique.csv", 'w+') as f:
            f.write(f"{self.clock_in.get()},{nb_late}")

"""if __name__ == "__main__":
    root = CTk()
    obj = Workspacemanager1(root)
    root.mainloop()"""