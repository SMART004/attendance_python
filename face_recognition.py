from tkinter import *
from tkinter import messagebox

import customtkinter
from customtkinter import *
from PIL import Image, ImageTk
import cv2.face
import mysql.connector
import cv2
from datetime import datetime

from backend.api import mark_attendance

date_today = datetime.now().date()
now = datetime.now()
enter_time = now.strftime("%H:%M:%S")
const_time = enter_time
resp = False

class face_recognition:
    def __init__(self, master):
        self.master = master
        self.master.geometry("1330x695+0+0")
        self.master.title("ChronoMaster")
        self.master.resizable(False, False)
        self.master.iconbitmap("assets/logo1.ico")
        #self.master.config(bg="#004")

        self.id = StringVar()
        self.nom = StringVar()
        self.dep = StringVar()
        self.photo = StringVar()

        bg = Image.open("assets/background.png")
        # bg = bg.resize((1330, 100))
        self.bg = CTkImage(bg, size=(1330, 100))

        bg_img = CTkLabel(self.master, image=self.bg, width=1330, height=100, text=None)
        bg_img.place(x=0, y=0)

        """bar_label = Label(bg_img, bg="white")
        bar_label.place(x=0, y=90, width=1330, height=50)"""

        # title
        title_label = CTkLabel(self.master, text="RECONNAISSANCE FACIALE", font=("times new roman", 35, "bold"), text_color="#31dd4e"
                               , width=1330, height=50)
        title_label.place(x=0, y=100)

        ret = Image.open("assets/annuler.png")
        # ret = ret.resize((50, 45))
        self.btn = CTkImage(ret, size=(50, 45))
        returnbtn = CTkButton(title_label, command=self.back, image=self.btn, width=50, height=45
                              , bg_color="transparent", fg_color="transparent", text=None, hover=False)
        returnbtn.place(x=10, y=0)


        main_frame = CTkFrame(self.master, width=1330, height=580)
        main_frame.place(x=0, y=155)

        #frame recognizer
        reco = CTkFrame(main_frame, width=500, height=400)
        reco.place(x=200, y=20)
        img = Image.open("assets/face-scan.png")
        # ret = ret.resize((50, 45))
        self.img = CTkImage(img, size=(340, 360))
        self.img_bg = CTkLabel(reco, image=self.img, width=50, height=45
                              , bg_color="transparent", fg_color="transparent", text=None)
        self.img_bg.place(x=80, y=10)

        #frame info
        self.info = CTkFrame(main_frame, width=300, height=400)
        self.info.place(x=800, y=20)

        iD = CTkLabel(self.info, text="ID: ", text_color="green", font=("Arial", 12, "bold"), width=30, height=40)
        iD.place(x=0, y=0)
        self.val_iD = CTkLabel(self.info, font=("Arial", 12, "bold"),  width=80, height=40)
        self.val_iD.place(x=110, y=0)

        nom = CTkLabel(self.info, text="Nom: ", text_color="green", font=("Arial", 12, "bold"), width=50, height=40)
        nom.place(x=0, y=50)
        self.val_nom = CTkLabel(self.info, font=("Arial", 12, "bold"), width=80, height=40)
        self.val_nom.place(x=110, y=50)

        dep = CTkLabel(self.info, text="Departement: ", text_color="green", font=("Arial", 12, "bold"), width=110, height=40)
        dep.place(x=0, y=100)
        self.val_dep = CTkLabel(self.info, font=("Arial", 12, "bold"), width=80, height=40)
        self.val_dep.place(x=110, y=100)

        self.marked = CTkLabel(self.info, text="En Attente", fg_color="green",
                          text_color="black", font=("times new roman", 14, "italic"), width=250, height=40)
        self.marked.place(x=20, y=200)

        btn = CTkButton(self.info, cursor="hand2", command=self.face_reco, text="commencer",
                        font=("times new roman", 14, "bold"),  width=250, height=40)
        btn.place(x=20, y=300)
    def face_reco(self):
        self.photo.set("")

        def draw_boundray(img, classfier, scaleFactor, minNeighbors, color, text, clf):
            gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classfier.detectMultiScale(gray_img, scaleFactor, minNeighbors)

            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img,(x,y), (x+w,y+h),(0,255,0),3)
                id, predict = clf.predict(gray_img[y:y+h, x:x+w])
                confidence = int(100*(1-predict/300))
                print(confidence)

                conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
                cursor = conn.cursor()

                cursor.execute("select nom from employe where id="+str(id))
                name = cursor.fetchone()
                print(name, id)
                name = "+".join(name)

                cursor.execute("select dep from employe where id="+str(id))
                dep = cursor.fetchone()
                print(dep)
                dep = "+".join(dep)

                cursor.execute("select photo from employe where id=" + str(id))
                photo = cursor.fetchone()
                print(photo)
                photo = "+".join(photo)

                ass_id = 0


                if confidence>77:
                    cv2.putText(img, f"Nom:{name}", (x,y-55), cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)
                    cv2.putText(img, f"Departement:{dep}", (x,y-30), cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)

                    self.photo.set(photo)

                    img = Image.open(photo)
                    self.img = CTkImage(img, size=(340, 360))

                    self.img_bg.configure(image=self.img)
                    self.val_iD.configure(text=f"{str(id)}")
                    self.val_nom.configure(text=f"{name}")
                    self.val_dep.configure(text=f"{dep}")
                    self.marked.configure(text="Enregistré")

                    #self.markAttendance(name, dep, str(id), ass_id)
                    mark_attendance(id, date_today, const_time, self.master, self.marked)
                else:
                    cv2.rectangle(img,(x,y), (x+w,y+h),(0,0,0),3)
                    cv2.putText(img, "Inconnu", (x,y-55), cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),3)

                    self.photo.set("")
                    img = Image.open("assets/face-scan.png")
                    self.img = CTkImage(img, size=(340, 360))

                    self.val_iD.configure(text="")
                    self.val_nom.configure(text="")
                    self.val_dep.configure(text="")
                    self.img_bg.configure(image=self.img)
                    self.marked.configure(text="En Attente")


                coord = [x,y,w,h]

            return coord

        def recognizer(img, clf, faceCascade):
            coord = draw_boundray(img, faceCascade, 1.3,10,(255,255,255), "Face", clf)
            return img

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer.create()
        clf.read("classifier.xml")


        cap = cv2.VideoCapture(0)

        while True:
            ret, img = cap.read()
            img = recognizer(img, clf, faceCascade)
            cv2.imshow("Bienvenue à vous", img)

            print(self.photo.get())

            if cv2.waitKey(1)==13 or self.photo.get()!="":
                break
        cap.release()
        cv2.destroyAllWindows()

    def back(self):
        self.master.destroy()


if __name__ == "__main__":
    root = CTk()
    obj = face_recognition(root)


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