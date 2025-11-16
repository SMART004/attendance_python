from tkinter import *
from tkinter import messagebox, simpledialog

import customtkinter
import mysql.connector
from customtkinter import *
from PIL import Image, ImageTk
from face_recognition import face_recognition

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

# color
# blue=(#361d8f,#004, #59888b)
# green = (#169e75, #32bd93, #31f752, #31dd4e)
# red = (#ee4029)
# gray = #a8a4a4
# black = #141211
# orange = #d6802f

class Workspacemanager2:
    def __init__(self, master, data):
        self.data = data
        self.master = master
        self.master.geometry("1330x695+0+0")
        self.master.title("ChronoMaster")
        self.master.resizable(False, False)
        self.master.iconbitmap("assets/logo1.ico")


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

        profil_btn = CTkButton(self.master, image=self.img, text="Profile", compound="top",
                               font=("times new roman", 20, "bold"), command=self.profile, width=130, height=130,
                               cursor="hand2")
        profil_btn.place(x=420, y=250)

        # faceRec btn
        facerec = Image.open("assets/facial-recognition.png")
        self.img2 = CTkImage(facerec, size=(130, 130))

        face_btn = CTkButton(self.master, image=self.img2, text="Reconnaisance faciale",font=("times new roman", 20, "bold"),
                             command=self.faceReco, compound="top",
                          cursor="hand2", width=130, height=130)
        face_btn.place(x=820, y=250)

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
                        text="X", font=("times new roman", 20, "bold"), text_color="red",fg_color="transparent", hover=False)
        close.place(x=295, y=10)

        firstname = CTkEntry(frame1, textvariable=self.nom, width=250, corner_radius=50, state="disabled")
        firstname.place(x=70, y=50)

        lastname = CTkEntry(frame1, textvariable=self.prenom, width=250, corner_radius=50,state="disabled")
        lastname.place(x=70, y=100)

        email = CTkEntry(frame1, textvariable=self.email, width=250, corner_radius=50,state="disabled")
        email.place(x=70, y=150)

        phone = CTkEntry(frame1, textvariable=self.phone, width=250, corner_radius=50,state="disabled")
        phone.place(x=70, y=200)

        department = CTkEntry(frame1, textvariable=self.dep, width=250, corner_radius=50,state="disabled")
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
                messagebox.showerror("Error", f"Nouveau mot de passe trop court ou ne contient pas de chiffre", parent=self.master)

        except Exception as ex:
            messagebox.showerror("Erreur", f"{str(ex)}", parent=self.master)



    def faceReco(self):
        self.new_window = CTkToplevel(self.master)
        self.app = face_recognition(self.new_window)


if __name__ == "__main__":
    root = CTk()
    obj = Workspacemanager2(root)
    root.mainloop()