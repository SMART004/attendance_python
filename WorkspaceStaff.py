from datetime import datetime
from tkinter import *
from tkinter import ttk, messagebox, simpledialog

import customtkinter
import mysql.connector
from customtkinter import *
from PIL import Image, ImageTk
from backend.api import add_conge, get_late, add_absence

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

class WorkspaceStaff:
    def __init__(self, master, data):
        self.data = data
        self.master = master
        self.master.geometry("1330x695+0+0")
        self.master.title("ChronoMaster")
        self.master.resizable(False, False)
        self.master.iconbitmap("assets/logo1.ico")

        self.nom = StringVar()
        self.nom.set(self.data[1])
        self.id = StringVar()
        self.id.set(self.data[0])
        self.type_conge = StringVar()
        self.day_in = StringVar()
        self.month_in = StringVar()
        self.year_in = StringVar()
        self.day_out = StringVar()
        self.month_out = StringVar()
        self.year_out = StringVar()
        self.date_in = StringVar()
        self.date_out = StringVar()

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

        self.val = StringVar()
        self.total = StringVar()
        self.clock_in = StringVar()

        self.motif = StringVar()

        get_late(self.id.get(), self.val, self.total, self.clock_in, datetime.now().date())

        bg = Image.open("assets/background.png")
        self.bg = CTkImage(bg, size=(1330, 100))

        bg_img = CTkLabel(self.master, image=self.bg, width=1330, height=100, text=None)
        bg_img.place(x=0, y=0)


        # title
        frame = CTkFrame(self.master, width=1330, height=50)
        frame.place(x=0, y=100)
        title_label = CTkLabel(frame, text=f"Bienvenue a vous {self.nom.get()}",
                            font=("times new roman", 35, "bold"), width=1330, height=50, text_color="#31dd4e")
        title_label.place(x=0, y=0)

        message = Image.open("assets/e-mail.png")
        self.img5 = CTkImage(message, size=(50, 45))

        message = CTkButton(title_label, image=self.img5, text=None, cursor="hand2", width=50, height=45, bg_color="transparent",
                           fg_color="transparent", hover=False,
                           font=("times new roman", 15, "bold"), command=self.mesgRecv)
        message.place(x=70, y=0)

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

        profil_btn = CTkButton(self.master, image=self.img, text="Profile", compound="top",
                            font=("times new roman", 20, "bold"), command=self.profile, width=130, height=130,cursor="hand2")
        profil_btn.place(x=220, y=250)

        # getHoly btn
        getHoly = Image.open("assets/OIP (4).jfif")
        self.img2 = CTkImage(getHoly, size=(130, 130))

        getHoly_btn = CTkButton(self.master, image=self.img2, text="Demande Conges", compound="top",
                            font=("times new roman", 20, "bold"), command=self.get_holidays,cursor="hand2", width=130, height=130)
        getHoly_btn.place(x=600, y=250)

        # getAbsence btn
        getabsence = Image.open("assets/OIP (2).jfif")
        self.img2 = CTkImage(getabsence, size=(130, 130))

        getabsence_btn = CTkButton(self.master, image=self.img2, text="Demande Absence", compound="top",
                                font=("times new roman", 20, "bold"), command=self.get_absences, cursor="hand2",
                                width=130, height=130)
        getabsence_btn.place(x=1000, y=250)


        frame_ret = CTkFrame(self.master, width=300, height=100, corner_radius=20)
        frame_ret.place(x=320, y=500)

        ret_title = CTkLabel(frame_ret, text="Nombre de retards", font=("times new roman", 13, "bold"))
        ret_title.place(x=100, y=4)

        value = CTkLabel(frame_ret, text=f"{self.val.get()}", font=("times new roman", 35, "bold"))
        value.place(x=95, y=40)

        text = CTkLabel(frame_ret, text="sur", font=("times new roman", 15, "bold"))
        text.place(x=140, y=50)

        total = CTkLabel(frame_ret, text=f"{self.total.get()}", font=("times new roman", 20, "bold"))
        total.place(x=180, y=50)

        frame2 = CTkFrame(self.master, width=300, height=100, corner_radius=20)
        frame2.place(x=800, y=500)

        date_title = CTkLabel(frame2, text="Date", font=("times new roman", 13, "bold"))
        date_title.place(x=130, y=4)

        date = CTkLabel(frame2, text=f"{datetime.now().date()}", font=("times new roman", 20, "bold"))
        date.place(x=100, y=25)

        clock_title = CTkLabel(frame2, text="Heure d'arrivée", font=("times new roman", 13, "bold"))
        clock_title.place(x=100, y=50)

        clock = CTkLabel(frame2, text=f"{self.clock_in.get()}", font=("times new roman", 20, "bold"))
        clock.place(x=110, y=75)


        # footer
        foot_label = CTkLabel(self.master, text="POWERED BY SMA 2024.", text_color="#31dd4e",
                              font=("times new roman", 10, "bold"),
                              fg_color="#141211", bg_color="#31dd4e", width=1330, height=50)
        foot_label.place(x=0, y=650)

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

    def get_holidays(self):
        self.root = CTkToplevel()
        self.root.geometry("620x300+350+140")
        self.root.overrideredirect(True)
        self.root.configure(fg_color="#cacaca")

        self.day_in.set("1")
        self.year_in.set("2024")
        self.month_in.set("1")
        self.day_out.set("1")
        self.year_out.set("2024")
        self.month_out.set("1")

        date_in = CTkLabel(self.root, text="Debut: ", font=("times new roman", 12, "bold"))
        date_in.place(x=180, y=20)

        List1 = []
        for i in range(31):
            List1.append(f"{i+1}")

        List2 = []
        for i in range(12):
            List2.append(f"{i+1}")

        List3 = []
        for i in range(2024,4001):
            List3.append(f"{i}")

        entry_day_in_combo = CTkOptionMenu(self.root,
                                         values=List1,
                                         variable=self.day_in,
                                         dropdown_fg_color="black",
                                         dropdown_text_color="white",
                                         width=50)
        entry_day_in_combo.place(x=240, y=20)

        entry_month_in_combo = CTkOptionMenu(self.root,
                                        values=List2, variable=self.month_in,
                                        dropdown_fg_color="black", dropdown_text_color="white", width=50)
        entry_month_in_combo.place(x=305, y=20)

        entry_year_in_combo = CTkOptionMenu(self.root,
                                        values=List3, variable=self.year_in,
                                        dropdown_fg_color="black", dropdown_text_color="white", width=50)
        entry_year_in_combo.place(x=370, y=20)

        date_out_label = CTkLabel(self.root, text="Fin: ", font=("times new roman", 12, "bold"))
        date_out_label.place(x=180, y=60)


        entry_day_out_combo = CTkOptionMenu(self.root,
                                         values=List1, variable=self.day_out,
                                         dropdown_fg_color="black", dropdown_text_color="white", width=50)
        entry_day_out_combo.place(x=240, y=60)

        entry_month_out_combo = CTkOptionMenu(self.root,
                                        values=List2, variable= self.month_out,
                                        dropdown_fg_color="black", dropdown_text_color="white", width=50)
        entry_month_out_combo.place(x=305, y=60)

        entry_year_out_combo = CTkOptionMenu(self.root,
                                        values=List3, variable= self.year_out,
                                        dropdown_fg_color="black", dropdown_text_color="white", width=50)
        entry_year_out_combo.place(x=370, y=60)

        self.type_combo = ttk.Combobox(self.root, font=("times new roman", 13, "bold"), state="readonly",
                                      textvariable=self.type_conge)
        self.type_combo["values"] = ("selectionner type congé", "Congé payé", "Congé de maternité", "Congé maladif", "Congé évènement familial")
        self.type_combo.current(0)
        self.type_combo.place(x=150, y=150, width=300)

        save_btn = CTkButton(self.root, command=self.envoyer, text="Envoyer",
                             font=("times new roman", 13, "bold"), width=150)
        save_btn.place(x=150, y=250)
        back_btn = CTkButton(self.root, text="Annuler", command=self.root.destroy,
                             font=("times new roman", 13, "bold"), fg_color="red", hover=False, width=150)
        back_btn.place(x=330, y=250)

    def envoyer(self):
        day_in = int(self.day_in.get())
        month_in = int(self.month_in.get())
        year_in = int(self.year_in.get())
        self.date_in.set(str(datetime(year_in, month_in, day_in).date()))

        day_out = int(self.day_out.get())
        month_out = int(self.month_out.get())
        year_out = int(self.year_out.get())
        self.date_out.set(str(datetime(year_out, month_out, day_out).date()))

        if self.type_conge.get() == "selectionner type congé":
            messagebox.showerror("erreur!!!", "champ vide", parent=self.root)
        else:
            add_conge(self.id.get(), self.date_in.get(), self.date_out.get(), self.type_conge.get(), self.root)
            self.type_conge.set("selectionner type congé")

    def get_absences(self):
        self.root = CTkToplevel()
        self.root.geometry("620x300+350+140")
        self.root.overrideredirect(True)
        self.root.configure(fg_color="#cacaca")

        self.title = CTkLabel(self.root, text="Motif:", font=("times new roman", 13, "bold"))
        self.title.place(x=150, y=10)

        self.text = CTkEntry(self.root, fg_color="#a8a4a4",
                               bg_color="black", width=400, height=120, corner_radius=0, textvariable=self.motif)
        self.text.place(x=150, y=50)

        save_btn = CTkButton(self.root, command=self.sendAbsence, text="Envoyer",
                             font=("times new roman", 13, "bold"), width=150)
        save_btn.place(x=150, y=250)
        back_btn = CTkButton(self.root, text="Annuler", command=self.root.destroy,
                             font=("times new roman", 13, "bold"), fg_color="red", hover=False, width=150)
        back_btn.place(x=330, y=250)

    def sendAbsence(self):
        if self.motif.get() == "":
            messagebox.showerror("erreur!!!", "champ vide", parent=self.root)
        else:
            add_absence(self.id.get(), self.motif.get(), self.root)
            self.motif.set("")


    def mesgRecv(self):
        messages = []
        dates = []

        self.root = CTkToplevel()
        self.root.geometry("520x400+350+140")
        self.root.overrideredirect(True)
        self.root.configure(fg_color="#cacaca")

        close = CTkButton(self.root, command=self.root.destroy, cursor="hand2",
                          text="X", font=("times new roman", 20, "bold"), text_color="red", fg_color="transparent",
                          hover=False)
        close.place(x=420, y=10)

        message_title = CTkLabel(self.root, text="Vos messages", font=("Arial", 18), fg_color="transparent",
                           bg_color="transparent",)
        message_title.place(x=200, y=10)

        self.message_box = CTkScrollableFrame(self.root, width=400, height=300)
        self.message_box.place(x=50, y=40)

        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("select * from conges where user_id=%s", (self.id.get(), ))
        res = cursor.fetchall()

        cursor.execute("select * from absences where user_id=%s", (self.id.get(),))
        result = cursor.fetchall()

        cursor.execute("select count(*) from retard_view where user_id=%s", (self.id.get(), ))
        resul = cursor.fetchone()

        if len(res) != 0:
            for x in res:
                if x[4] == "approuvé":
                    message = "Votre demande de congé a été approuvé.\nVeuillez vous rapprocher du RH pour plus d'informations."
                    messages.append(message)
                    date = f"approuvé le {x[6]}"
                    dates.append(date)
                elif x[4] == "rejeté":
                    message = "Votre demande de congé  a été rejeté.\nVeuillez vous rapprocher du RH pour plus d'informations."
                    messages.append(message)
                    date = f"rejeté le {x[6]}"
                    dates.append(date)

        if len(result) != 0:
            for x in result:
                if x[4] == "approuvé":
                    message = "Votre demande d'absence a été approuvé.\nVeuillez vous rapprocher du RH pour plus d'informations."
                    messages.append(message)
                    date = f"approuvé le {x[3]}"
                    dates.append(date)
                elif x[4] == "rejeté":
                    message = "Votre demande d'absence  a été rejeté.\nVeuillez vous rapprocher du RH pour plus d'informations."
                    messages.append(message)
                    date = f"rejeté le {x[3]}"
                    dates.append(date)

        if resul[0] == 3:
            msg_ret = "Vous êtes convoqué chez le RH pour\nun problème d'assiduité."
            messages.append(msg_ret)
            date_now = f"{datetime.now().date()}"
            dates.append(date_now)

        conn.commit()
        conn.close()

        if len(messages) == 0:
            alert = CTkLabel(self.message_box, text= "Aucun message encore", font=("Arial", 18, "bold"), text_color="gray")
            alert.pack(pady=50)
        else:
            for i, d in zip(messages, dates):
                messagef = CTkFrame(self.message_box, width=400, height=50, corner_radius=50, fg_color="gray")
                messagef.pack(pady=20)
                message = CTkLabel(messagef, text=f"{i}", font=("times new roman", 12), fg_color="transparent", bg_color="transparent")
                message.place(x=10, y=4)
                dat = CTkLabel(messagef, text=f"{d}", font=("times new roman", 9), text_color="#cacaca", fg_color="transparent",
                                       bg_color="transparent")
                dat.place(x=280, y=25)


if __name__ == "__main__":
    root = CTk()
    obj = WorkspaceStaff(root)

    root.mainloop()