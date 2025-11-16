import csv
from datetime import datetime, timedelta
from tkinter import messagebox
from tkinter import *
from PIL import Image
import mysql.connector
import random
import string
import cv2
import os
import numpy as np
import bcrypt

now = datetime.now()
mydata = []

def generate_password(length):
    char = string.ascii_letters + string.digits
    passwords = ''.join(random.choice(char) for i in range(length))
    return passwords

password = generate_password(8)

with open("politique.csv") as f:
    csvread = csv.reader(f, delimiter=",")
    for i in csvread:
        mydata.append(i)

print(mydata[0][0], mydata[0][1], mydata)

def add_data(dep, nom, prenom, email, phone, photo, root, table):
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("insert into employe values(%s, %s, %s, %s, %s, %s, %s, %s, %s)",
                       (None, nom, prenom, email, phone, password, "employe", dep, photo))
        conn.commit()
        fetch_data(table)
        conn.close()
        messagebox.showinfo("Succès", "enregistrement réussie", parent=root)
    except Exception as ex:
        messagebox.showerror("Erreur!!!", f"{str(ex)}", parent=root)

def add_conge(userid, date_in, date_out, type_conge, root):
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("insert into conges(user_id, date_in, date_out, type_conge) values(%s, %s, %s, %s)",
                       (userid, date_in, date_out, type_conge))
        conn.commit()
        conn.close()
        messagebox.showinfo("Succès", "Votre demande a été envoyé", parent=root)
    except Exception as ex:
        messagebox.showerror("Erreur!!!", f"{str(ex)}", parent=root)

def add_absence(userid, motif, root):
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("insert into absences(user_id, motif) values(%s, %s)",
                       (userid, motif))
        conn.commit()
        conn.close()
        messagebox.showinfo("Succès", "Votre demande a été envoyé", parent=root)
    except Exception as ex:
        messagebox.showerror("Erreur!!!", f"{str(ex)}", parent=root)

def fetch_data_conge(table):
    conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
    cursor = conn.cursor()
    cursor.execute("select * from conge_view")
    res = cursor.fetchall()

    if len(res) != 0:
        table.delete(*table.get_children())
        for i in res:
            table.insert("", END, values=i)
        conn.commit()
    conn.close()

def fetch_data_abs(table):
    conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
    cursor = conn.cursor()
    cursor.execute("select * from abs_view")
    res = cursor.fetchall()

    if len(res) != 0:
        table.delete(*table.get_children())
        for i in res:
            table.insert("", END, values=i)
        conn.commit()
    conn.close()

def mark_attendance(userid, date, clock_in, root, marked):
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("select count(*) from horaires where user_id=%s and date_today=%s",
                       (userid, date))
        res = cursor.fetchone()
        clock_in_today = res[0]

        if clock_in_today == 0:
            enter_time_obj = now.strptime(clock_in, "%H:%M:%S")
            ret_time_obj = now.strptime("01:00:00", "%H:%M:%S").time()
            clock_prev_obj = now.strptime(mydata[0][0], "%H:%M:%S")
            heure_retard = clock_prev_obj + timedelta(hours=ret_time_obj.hour, minutes=ret_time_obj.minute,
                                                      seconds=ret_time_obj.second)

            print(heure_retard.time())

            cursor.execute("insert into horaires(user_id, date_today, clock_in) values(%s, %s, %s)",
                           (userid, date, clock_in))

            if enter_time_obj.time() < heure_retard.time():
                pass
            elif enter_time_obj.time() >= heure_retard.time():
                cursor.execute("insert into retard(user_id, date_save, clock_in) values(%s, %s, %s)",
                               (userid, date, clock_in))

            conn.commit()
        else:
            exit_time = datetime.now().time().strftime("%H:%M:%S")
            enter_time_obj = now.strptime(clock_in, "%H:%M:%S")
            exit_time_obj = now.strptime(exit_time, "%H:%M:%S")
            time_working = exit_time_obj - enter_time_obj
            cursor.execute("update horaires set clock_out=%s, total_clock=%s where user_id=%s and date_today=%s and clock_out is NULL",
                               (exit_time, time_working, userid, date))
            marked.configure(text="Bon travail")
            conn.commit()
        conn.close()
    except Exception as ex:
        messagebox.showerror("Erreur!!!", f"{str(ex)}", parent=root)


def fetch_data(table):
    conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
    cursor = conn.cursor()
    cursor.execute("select id,nom,prenom,email,telephone,role,dep from employe")
    res = cursor.fetchall()

    if len(res) != 0:
        table.delete(*table.get_children())
        for i in res:
            table.insert("", END, values=i)
        conn.commit()
    conn.close()

def fetch_data_att(table):
    conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
    cursor = conn.cursor()
    cursor.execute("select * from hor_view")
    res = cursor.fetchall()

    if len(res) != 0:
        table.delete(*table.get_children())
        for i in res:
            table.insert("", END, values=i)
        conn.commit()
    conn.close()
    return  res

def get_late(userid, nb_late, total_late, clock_in, date):
    conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
    cursor = conn.cursor()
    cursor.execute("select count(*) from retard_view where user_id=%s", (userid, ))
    res = cursor.fetchone()
    print(res[0])

    nb_late.set(res[0])
    total_late.set(mydata[0][1])

    cursor.execute("select clock_in from horaires where user_id=%s and date_today=%s", (userid, date))
    resul = cursor.fetchone()
    print(resul)

    if resul == None:
        clock_in.set("00:00:00")
    else:
        clock_in.set(resul[0])

    if res[0] == mydata[0][1]:
        cursor.execute("delete from retard where user_id = %s", (userid, ))
        conn.commit()

    conn.commit()
    conn.close()


def update_data(iD, nom, prenom, email, telephone, dep, photo, root, table):
    try:
        response = messagebox.askyesno("modifier", "Etes-vous sûr de vouloir modifier les informations de cet employé",
                                       parent=root)
        if response > 0:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
            cursor = conn.cursor()
            cursor.execute("update employe set dep=%s,nom=%s, prenom=%s, email=%s, telephone=%s,photo=%s where id=%s", (
                dep, nom, prenom, email, telephone, photo, iD
            ))
        else:
            if not response:
                return
        conn.commit()
        fetch_data(table)
        conn.close()
        messagebox.showinfo("Succès", "Informations de l'employé modifié", parent=root)
    except Exception as ex:
        messagebox.showerror("Erreur", f"{str(ex)}", parent=root)


def delete_data(id, root, table):
    try:
        response = messagebox.askyesno("suppression", "Etes-vous sûr de vouloir supprimer les informations de cet employe?",
                                       parent=root)
        if response > 0:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
            cursor = conn.cursor()
            cursor.execute("delete from employe where id=%s",(id,))
        else:
            if not response:
                return
        conn.commit()
        fetch_data(table)
        conn.close()
        messagebox.showinfo("Succès", "suppression réussie", parent=root)
    except Exception as ex:
        messagebox.showerror("Erreur!!!", f"{str(ex)}", parent=root)


def generate_data(nom, prenom, email, telephone, dep, photo, ide, root, table):
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("select * from employe")
        res = cursor.fetchall()
        iD = 0

        for i in res:
            iD+=1
        
        cursor.execute("update employe set dep=%s,nom=%s, prenom=%s, email=%s, telephone=%s,photo=%s where id=%s", (
                dep, nom, prenom, email, telephone, f"data/user.{str(ide)}.1.jpg", ide
            ))
        conn.commit()
        fetch_data(table)
        conn.close()

        face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

        def face_cropped(img):
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_classifier.detectMultiScale(gray,1.3,5)

            for (x,y,w,h) in faces:
                face_cropped = img[y:y+h,x:x+w]
                return face_cropped
            
        cap = cv2.VideoCapture(0)
        img_id = 0
        while True:
            ret,frame = cap.read()
            face = face_cropped(frame)
            if face is not None:
                img_id+=1
                face_resized = cv2.resize(face_cropped(frame), (450,450))
                face_resized = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)
                file_name_path = "data/user."+str(ide)+"."+str(img_id)+".jpg"
                cv2.imwrite(filename=file_name_path, img=face_resized)
                cv2.putText(face_resized, str(img_id), (50,50), cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                cv2.imshow("Detection visage", face_resized)

            if cv2.waitKey(1)==13 or int(img_id)==30:
                break
        
        cap.release()
        cv2.destroyAllWindows()
        messagebox.showinfo("Resultat", "Génération de données accomplie", parent=root)
        train_classifier(root)

    except Exception as ex:
         messagebox.showerror("Erreur!!!", f"{str(ex)}", parent=root)

def train_classifier(root):
    data_dir = ("data")
    path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

    faces = []
    ids = []

    for img in path:
        image = Image.open(img).convert('L')
        imgNumpy = np.array(image, 'uint8')
        id = int(os.path.split(img)[1].split('.')[1])
        cv2.imshow("train test", imgNumpy)

        faces.append(imgNumpy)
        ids.append(id)
        cv2.waitKey(1)==13
    ids = np.array(ids)

    classfier = cv2.face.LBPHFaceRecognizer.create()
    classfier.train(faces, ids)
    classfier.write("classifier.xml")
    cv2.destroyAllWindows()
    messagebox.showinfo("Result", "Test du jeu de données terminé", parent=root)


def reject_holidays(iD, table, root):
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("update conges set statut=%s, date_save=%s where id_conge=%s", (
            "rejeté", datetime.now(), iD
        ))
        conn.commit()
        fetch_data_conge(table)
        conn.close()
        messagebox.showinfo("Succès", "Réponse envoyée", parent=root)
    except Exception as ex:
        messagebox.showerror("Erreur", f"{str(ex)}", parent=root)


def accepted_holidays(iD, table, root):
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("update conges set statut=%s, date_save=%s where id_conge=%s", (
            "approuvé", datetime.now(), iD
        ))
        conn.commit()
        fetch_data_conge(table)
        conn.close()
        messagebox.showinfo("Succès", "Réponse envoyée", parent=root)

    except Exception as ex:
        messagebox.showerror("Erreur", f"{str(ex)}", parent=root)

def reject_absences(iD, table, root):
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("update absences set statut=%s, date_save=%s where id_abs=%s", (
            "rejeté", datetime.now(), iD
        ))
        conn.commit()
        fetch_data_abs(table)
        conn.close()
        messagebox.showinfo("Succès", "Réponse envoyée", parent=root)
    except Exception as ex:
        messagebox.showerror("Erreur", f"{str(ex)}", parent=root)


def accepted_absences(iD, table, root):
    try:
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()
        cursor.execute("update absences set statut=%s, date_save=%s where id_abs=%s", (
            "approuvé", datetime.now(), iD
        ))
        conn.commit()
        fetch_data_abs(table)
        conn.close()
        messagebox.showinfo("Succès", "Réponse envoyée", parent=root)

    except Exception as ex:
        messagebox.showerror("Erreur", f"{str(ex)}", parent=root)
