from tkinter import *
from tkinter import messagebox
import customtkinter
from customtkinter import *
from PIL import Image, ImageTk
from splash import Splash
import time
import mysql.connector
import cv2
from WorkSpaceManager1 import Workspacemanager1
from WorkSpaceManager2 import Workspacemanager2
from WorkspaceStaff import WorkspaceStaff

customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

resus = []

class connexion:
    def __init__(self, master):
        self.master = master
        self.master.geometry("400x450+350+0")
        self.master.title("ChronoMaster")
        self.master.resizable(False, False)
        self.master.iconbitmap("assets/logo1.ico")

        self.mail = StringVar()
        self.pwd = StringVar()
        self.photo = StringVar()
        self.status = StringVar()
        self.res = StringVar()

        bg = Image.open("assets/login.png")
        image = CTkImage(bg, size=(100, 100))

        Login_label = CTkLabel(self.master, text="Connexion", font=("Helvetia", 25, "bold"), image=image, compound="top")
        Login_label.place(x=140, y=20)

        mail_label = CTkLabel(self.master, text="Email:", font=("Helvetia", 15, "bold"))
        mail_label.place(x=13, y=180)

        self.mail_entry = CTkEntry(self.master,textvariable=self.mail,
                                   border_color="green", font=("Roboto", 15), width=230)
        self.mail_entry.place(x=120, y=180)

        pwd_label = CTkLabel(self.master, text="Mot de passe:", font=("Helvetia", 15, "bold"))
        pwd_label.place(x=13, y=250)

        self.pass_entry = CTkEntry(self.master,textvariable=self.pwd,
                                   border_color="green", font=("Roboto", 15), width=230,
                              show="*")
        self.pass_entry.place(x=120, y=250)

        eye = Image.open("assets/view.png")
        eye_2 = CTkImage(eye, size=(20, 20))

        eye_hide = Image.open("assets/hide.png")
        eye_1 = CTkImage(eye_hide, size=(20, 20))

        def isvisible():
            if eye_img.cget("image") == eye_1:
                eye_img.configure(image=eye_2)
                self.pass_entry.configure(show="")
            elif eye_img.cget('image') == eye_2:
                eye_img.configure(image=eye_1)
                self.pass_entry.configure(show="*")

        eye_img = CTkButton(self.master, image=eye_1, border_width=0, cursor="hand2", command=isvisible,
                            bg_color="transparent",
                            text=None, width=40, height=40, hover=False, fg_color="transparent")
        eye_img.place(x=355, y=250)

        self.submit = CTkButton(self.master, text="Se connecter", command=self.auth, hover_color="black", hover=True, cursor="hand2")
        self.submit.place(x=120, y=350)

        self.faceID = CTkButton(self.master, command=self.authID, text="faceID", cursor="hand2",
                                bg_color="transparent", fg_color="transparent", text_color="black",
                         font=("times new roman", 12), width=50)
        self.faceID.place(x=320, y=290)

    def auth(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
            cursor = conn.cursor()
            cursor.execute("select * from employe where email=%s and password=%s",
                            (self.mail.get(), self.pwd.get()))
            res = cursor.fetchone()
            if res!=None:
                if res[6] == "employe":
                    self.master.destroy()
                    self.new_window = CTk()
                    self.app = WorkspaceStaff(self.new_window, res)
                    self.new_window.mainloop()
                elif res[6] == "admin":
                    self.master.destroy()
                    self.new_window = CTk()
                    self.app = Workspacemanager1(self.new_window, res)
                    self.new_window.mainloop()
                else:
                    self.master.destroy()
                    self.new_window = CTk()
                    self.app = Workspacemanager2(self.new_window, res)
                    self.new_window.mainloop()
            else:
                messagebox.showerror("Erreur", "Aucun utilistateur trouvé")

            conn.commit()
            conn.close()
        except Exception as ex:
            messagebox.showerror("Erreur", f"{str(ex)}")

    def authID(self):
        global resus
        def draw_boundray(img, classfier, scaleFactor, minNeighbors, color, text, clf):
            gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classfier.detectMultiScale(gray_img, scaleFactor, minNeighbors)

            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                id, predict = clf.predict(gray_img[y:y + h, x:x + w])
                confidence = int(100 * (1 - predict / 300))
                print(confidence)

                conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
                cursor = conn.cursor()

                cursor.execute("select nom from employe where id=" + str(id))
                name = cursor.fetchone()
                print(name, id)
                name = "+".join(name)

                cursor.execute("select dep from employe where id=" + str(id))
                dep = cursor.fetchone()
                print(dep)
                dep = "+".join(dep)

                cursor.execute("select photo from employe where id=" + str(id))
                photo = cursor.fetchone()
                print(photo)
                photo = "+".join(photo)

                cursor.execute("select role from employe where id=" + str(id))
                status = cursor.fetchone()
                print(status)
                status = "+".join(status)

                cursor.execute("select * from employe where id=" + str(id))
                result = cursor.fetchone()
                print(result)


                if confidence > 77:
                    cv2.putText(img, f"Nom:{name}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)
                    cv2.putText(img, f"Departement:{dep}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255),
                                3)

                    self.photo.set(photo)
                    self.status.set(status)
                    self.res.set(result)
                    global resus
                    resus = result
                    print(resus[1])
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 0), 3)
                    cv2.putText(img, "Inconnu", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 3)

                coord = [x, y, w, h]

            return coord

        def recognizer(img, clf, faceCascade):
            coord = draw_boundray(img, faceCascade, 1.1, 10, (255, 255, 255), "Face", clf)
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
            print(self.status.get())
            print(self.res.get())
            print(resus)

            if cv2.waitKey(1) == 13 or self.photo.get() != "":
                break
        cap.release()
        cv2.destroyAllWindows()
        if len(resus) > 0:
            if self.status.get() == "employe":
                self.master.destroy()
                self.new_window = CTk()
                self.app = WorkspaceStaff(self.new_window, resus)
                self.new_window.mainloop()
            elif self.status.get() == "admin":
                self.master.destroy()
                self.new_window = CTk()
                self.app = Workspacemanager1(self.new_window, resus)
                self.new_window.mainloop()
            else:
                self.master.destroy()
                self.new_window = CTk()
                self.app = Workspacemanager2(self.new_window, resus)
                self.new_window.mainloop()


if __name__ == "__main__":
    def centerwindows(width, height, root):
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        # largeur du splashscreen
        x = (screen_width / 2) - (width / 2)
        # hauteur du splashscreen
        y = (screen_height / 2) - (height / 2)

        return int(x), int(y)


    root = Tk()
    root.withdraw()
    splash = Toplevel(root)
    x, y = centerwindows(550, 200, root)
    obj2 = Splash(splash, root, x, y)
    obj = connexion(root)

    time.sleep(3)

    root.deiconify()
    splash.destroy()
    root.mainloop()