from tkinter import *
from tkinter import ttk, messagebox
import customtkinter
from customtkinter import *
from PIL import Image, ImageTk
import mysql.connector
from backend.api import add_data, fetch_data, update_data, delete_data, generate_data


# color
# green = #31dd4e
# red = (#ee4029)

class Staff:
    def __init__(self, master):
        self.master = master
        self.master.geometry("1330x695+0+0")
        self.master.title("ChronoMaster")
        self.master.resizable(False, False)
        self.master.iconbitmap("assets/logo1.ico")
        #self.master.config(bg="#004")

        # ============ var =========
        self.dep = StringVar()
        self.nom = StringVar()
        self.prenom = StringVar()
        self.phone = StringVar()
        self.photo = StringVar()
        self.email = StringVar()
        self.id = StringVar()

        bg = Image.open("assets/background.png")
        # bg = bg.resize((1330, 100))
        self.bg = CTkImage(bg, size=(1330, 100))

        bg_img = CTkLabel(self.master, image=self.bg, width=1330, height=100, text=None)
        bg_img.place(x=0, y=0)

        # title
        title_label = CTkLabel(self.master, text="EQUIPE", font=("times new roman", 35, "bold"),
                               text_color="#31dd4e", width=1330, height=50)
        title_label.place(x=0, y=100)

        ret = Image.open("assets/annuler.png")
        # ret = ret.resize((50, 45))
        self.btn = CTkImage(ret, size=(50, 45))
        returnbtn = CTkButton(title_label, command=self.back, image=self.btn, width=50, height=45
                              , bg_color="transparent", fg_color="transparent", text=None, hover=False)
        returnbtn.place(x=10, y=0)

        # message
        # msg = Label(self.master, text="Erreur!!!", font=("times new roman", 13, "italic"), bg="red", fg="white")
        # msg.place(x=0, y=160, width=1330, height=40)

        # frame
        main_frame = CTkFrame(self.master, width=1330, height=450)
        main_frame.place(x=0, y=155)

        # data of staff
        # image left
        leftimg = Image.open("assets/partners.png")
        # leftimg = leftimg.resize((120, 400))
        self.img = CTkImage(leftimg, size=(120, 400))
        frame_img = CTkLabel(main_frame, image=self.img, width=120, height=400, text=None)
        frame_img.place(x=0, y=30)

        # right info
        frame = CTkFrame(main_frame, width=1150, height=380)
        frame.place(x=150, y=50)

        # search bar
        self.search = CTkOptionMenu(frame, values=["rechercher par", "nom", "prenom", "departement"],
                               dropdown_fg_color="black", dropdown_text_color="white", state="readonly")
        self.search.place(x=10, y=10)

        """search_combo = ttk.Combobox(main_frame, font=("times new roman", 13, "bold"), state="readonly")
        search_combo["values"] = ("selectionner", "tout", "nom", "prenom", "id", "téléphone")
        search_combo.current(0)
        search_combo.grid(row=0, column=1)"""

        self.search_entry = CTkEntry(frame, width=200, font=("times new roman", 13, "bold"))
        self.search_entry.place(x=200, y=10)

        self.search_btn = CTkButton(frame, text="Rechercher", width=17, command=self.search_employees,font=("times new roman", 13, "bold"), cursor="hand2")
        self.search_btn.place(x=450, y=10)

        # table
        table_frame = Frame(frame)
        table_frame.place(y=60, x=80, width=1000, height=300)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.staff_table = ttk.Treeview(table_frame, columns=(
            "id", "nom", "prenom", "email", "telephone", "role", "dep"), xscrollcommand=scroll_x.set,
                                        yscrollcommand=scroll_y.set)

        # scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        # scroll_x.config(command=self.staff_table.xview)
        scroll_y.config(command=self.staff_table.yview)

        self.staff_table.heading("id", text="Id")
        self.staff_table.heading("nom", text="Nom")
        self.staff_table.heading("prenom", text="Prenom")
        self.staff_table.heading("email", text="Email")
        self.staff_table.heading("telephone", text="Téléphone")
        self.staff_table.heading("role", text="Status")
        self.staff_table.heading("dep", text="Département")
        self.staff_table["show"] = "headings"

        self.staff_table.column("id", width=70)
        self.staff_table.column("nom", width=100)
        self.staff_table.column("prenom", width=120)
        self.staff_table.column("email", width=150)
        self.staff_table.column("telephone", width=120)
        self.staff_table.column("role", width=100)
        self.staff_table.column("dep", width=100)

        self.staff_table.pack(fill=BOTH, expand=1)
        self.staff_table.bind('<ButtonRelease>', self.get_cursor_focus)
        self.fetch_datas(self.staff_table)

        # other options
        save_btn = CTkButton(self.master, text="Enregistrer", command=self.save,
                             font=("times new roman", 13, "bold"), width=150, height=40)
        save_btn.place(x=200, y=620)


        takephoto_btn = CTkButton(self.master, command=self.generate, text="Prendre une photo",
                                  font=("times new roman", 13, "bold"), width=150, height=40)
        takephoto_btn.place(x=500, y=620)

        delete_btn = CTkButton(self.master, text="Supprimer", command=self.delete_func,
                               font=("times new roman", 13, "bold"), fg_color="red", hover=False, width=150, height=40)
        delete_btn.place(x=800, y=620)

        update_btn = CTkButton(self.master, text="Modifier", command=self.update_func,
                               font=("times new roman", 13, "bold"), width=150, height=40)
        update_btn.place(x=1100, y=620)

    def fetch_datas(self, table):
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


    def search_employees(self):
        keywords = self.search_entry.get().lower()
        resultats = self.search_employees_by_keyword(keywords)
        self.update_table(resultats)

    def search_employees_by_keyword(self, key):
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        cursor = conn.cursor()

        if self.search.get() == "nom":
            cursor.execute("select * from employe where nom like %s", (f"%{key}%",))
            resultat = cursor.fetchall()
            print(resultat)
            return resultat
        elif self.search.get() == "prenom":
            cursor.execute("select * from employe where prenom like %s", (f"%{key}%",))
            resultat = cursor.fetchall()
            print(resultat)
            return resultat
        elif self.search.get() == "departement":
            cursor.execute("select * from employe where dep like %s", (f"%{key}%",))
            resultat = cursor.fetchall()
            print(resultat)
            return resultat
        else:
            messagebox.showerror("Erreur", "Impossible de lancer la recherche", parent=self.master)
            self.fetch_datas(self.staff_table)
        return None

    def update_table(self, res):
        conn = mysql.connector.connect(host="localhost", user="root", password="", database="facereco")
        if len(res) != 0:
            self.staff_table.delete(*self.staff_table.get_children())
            for i in res:
                self.staff_table.insert("", END, values=i)
            conn.commit()
        else:
            messagebox.showerror("Erreur", "Aucun utilisateur trouvé", parent=self.master)
        conn.close()


    def save(self):
        self.root = CTkToplevel()
        self.root.geometry("630x600+350+30")
        self.root.overrideredirect(True)
        #self.root.config(bg="#361d8f")

        img = Image.open("assets/patient.png")
        #img = img.resize((50, 50))
        self.img2 = CTkImage(img, size=(50,50))

        title = CTkLabel(self.root, image=self.img2, compound=LEFT, text="Enregistrement",
                      font=("times new roman", 20, "bold"), width=630, height=50)
        title.place(x=0, y=10)

        firstname_label = CTkLabel(self.root, text="Nom: ", font=("times new roman", 12, "bold"))
        firstname_label.place(x=100, y=80)

        firstname_entry = CTkEntry(self.root, textvariable=self.nom, width=300, placeholder_text="Nom",
                                font=("times new roman", 12, "bold"))
        firstname_entry.place(x=170, y=80)
        """Frame(frame, width=405, height=2, bg="black").place(x=121, y=42)"""

        lastname_label = CTkLabel(self.root, text="Prenom: ", font=("times new roman", 12, "bold"))
        lastname_label.place(x=100, y=150)

        lastname_entry = CTkEntry(self.root, textvariable=self.prenom, width=300, placeholder_text="Prenom",
                               font=("times new roman", 12, "bold"))
        lastname_entry.place(x=170, y=150)
        """Frame(frame, width=405, height=2, bg="black").place(x=121, y=106)"""

        email_label = CTkLabel(self.root, text="Email: ", font=("times new roman", 12, "bold"))
        email_label.place(x=100, y=220)

        email_entry = CTkEntry(self.root, textvariable=self.email, width=300, placeholder_text="Email",
                            font=("times new roman", 12, "bold"))
        email_entry.place(x=170, y=220)
        """Frame(frame, width=405, height=2, bg="black").place(x=121, y=173)"""

        phone_label = CTkLabel(self.root, text="Téléphone: ", font=("times new roman", 12, "bold"))
        phone_label.place(x=100, y=290)

        phone_entry = CTkEntry(self.root, textvariable=self.phone, width=300, placeholder_text="Telephone",
                            font=("times new roman", 12, "bold"))
        phone_entry.place(x=170, y=290)

        self.dep_combo = ttk.Combobox(self.root, font=("times new roman", 13, "bold"), state="readonly", textvariable=self.dep)
        self.dep_combo["values"] = ("selectionner un departement", "Comptabilité", "DSI", "DAE", "Marketing", "DevOps")
        self.dep_combo.current(0)
        self.dep_combo.place(x=170, y=350, width=300)

        """self.dep_combo = CTkOptionMenu(self.root, values=["selectionner un departement", "Comptabilité", "DSI", "DAE", "Marketing", "DevOps"],
                               dropdown_fg_color="black", dropdown_text_color="white", width=300, state="readonly")
        self.dep_combo.place(x=170, y=350)"""
        #.dep.set(self.dep_combo.get())
        #print(self.dep)

        save_btn = CTkButton(self.root, command=self.ajouter, text="Enregistrer",
                             font=("times new roman", 13, "bold"), width=150)
        save_btn.place(x=150, y=450)
        back_btn = CTkButton(self.root, text="Annuler", command=self.root.destroy,
                          font=("times new roman", 13, "bold"), fg_color="red", hover=False, width=150)
        back_btn.place(x=350, y=450)

    def ajouter(self):
        if self.dep.get() == "selectionner un departement" or \
                self.nom.get() == "" or self.prenom.get() == "" or \
                self.phone.get() == "" or self.email.get() == "":
            messagebox.showerror("erreur!!!", "champ vide", parent=self.root)
        else:
            add_data(self.dep.get(), self.nom.get(), self.prenom.get(), self.email.get(), self.phone.get(),
                     self.photo.get(), root=self.root, table=self.staff_table)
            self.id.set("")
            self.nom.set("")
            self.prenom.set("")
            self.email.set("")
            self.phone.set("")
            self.dep.set("selectionner un departement")
            self.photo.set("")
            
    def delete_func(self):
        if self.id.get() == "":
            messagebox.showerror("erreur!!!", "aucun identifiant", parent=self.master)
        else:
            delete_data(self.id.get(),self.master,self.staff_table)

    def update_func(self):
        if self.id.get() == "":
            messagebox.showerror("erreur!!!", "aucun identifiant", parent=self.master)
        else:
            self.root1 = CTkToplevel()
            self.root1.geometry("630x600+350+30")
            self.root1.overrideredirect(True)
            #self.root1.config(bg="#361d8f")

            img = Image.open("assets/patient.png")
            # img = img.resize((50, 50))
            self.img2 = CTkImage(img, size=(50, 50))

            title = CTkLabel(self.root1, image=self.img2, compound=LEFT, text="Modification",
                          font=("times new roman", 20, "bold"), width=630, height=50)
            title.place(x=0, y=10)

            firstname_label = CTkLabel(self.root1, text="Nom: ", font=("times new roman", 12, "bold"))
            firstname_label.place(x=100, y=80)

            firstname_entry = CTkEntry(self.root1, textvariable=self.nom, width=300, placeholder_text="Nom",
                                       font=("times new roman", 12, "bold"))
            firstname_entry.place(x=170, y=80)

            lastname_label = CTkLabel(self.root1, text="Prenom: ", font=("times new roman", 12, "bold"))
            lastname_label.place(x=100, y=150)

            lastname_entry = CTkEntry(self.root1, textvariable=self.prenom, width=300, placeholder_text="Prenom",
                                      font=("times new roman", 12, "bold"))
            lastname_entry.place(x=170, y=150)

            email_label = CTkLabel(self.root1, text="Email: ", font=("times new roman", 12, "bold"))
            email_label.place(x=100, y=220)

            email_entry = CTkEntry(self.root1, textvariable=self.email, width=300, placeholder_text="Email",
                                   font=("times new roman", 12, "bold"))
            email_entry.place(x=170, y=220)

            phone_label = CTkLabel(self.root1, text="Téléphone: ", font=("times new roman", 12, "bold"))
            phone_label.place(x=100, y=290)

            phone_entry = CTkEntry(self.root1, textvariable=self.phone, width=300, placeholder_text="Telephone",
                                   font=("times new roman", 12, "bold"))
            phone_entry.place(x=170, y=290)


            self.up_dep_combo = ttk.Combobox(self.root1, font=("times new roman", 13, "bold"), state="readonly",
                                          textvariable=self.dep)
            self.up_dep_combo["values"] = (
            "selectionner un departement", "Comptabilité", "DSI", "DAE", "Marketing", "DevOps")
            self.up_dep_combo.current(0)
            self.up_dep_combo.place(x=170, y=350, width=300)

            """self.up_dep_combo = CTkOptionMenu(self.root1,
                                      values=["selectionner un departement", "Comptabilité", "DSI", "DAE", "Marketing",
                                              "DevOps"],
                                      dropdown_fg_color="black", dropdown_text_color="white",
                                              width=300, state="readonly")
            self.up_dep_combo.place(x=170, y=350)
            self.dep.set(self.up_dep_combo.get())"""

            update_btn = CTkButton(self.root1, command=self.modify, text="Appliquer",
                                   font=("times new roman", 13, "bold"), width=100)
            update_btn.place(x=150, y=450)
            updatephoto_btn = CTkButton(self.root1, command=self.generate_dataset, text="Modifier la photo",
                                        font=("times new roman", 13, "bold"), width=150)
            updatephoto_btn.place(x=350, y=450)
            back_btn = CTkButton(self.root1, text="Annuler", command=self.root1.destroy,
                              font=("times new roman", 13, "bold"), width=150, fg_color="red", hover=False)
            back_btn.place(x=250, y=500)

    def modify(self):
        if self.dep.get() == "selectionner un departement" or self.nom.get() == "" or self.prenom.get() == "" or self.phone.get() == "" or self.email.get() == "":
            messagebox.showerror("erreur!!!", "champ vide", parent=self.root1)
        else:
            update_data(dep=self.dep.get(), nom=self.nom.get(), prenom=self.prenom.get(), email=self.email.get(),
                        telephone=self.phone.get(), photo=self.photo.get(), iD=self.id.get(),
                        root=self.root1, table=self.staff_table)
            self.id.set("")
            self.nom.set("")
            self.prenom.set("")
            self.email.set("")
            self.phone.set("")
            self.dep.set("selectionner un departement")
            self.photo.set("")
            
    def generate_dataset(self):
        if self.dep.get() == "selectionner un departement" or \
                self.nom.get() == "" or self.prenom.get() == "" or \
                self.phone.get() == "" or self.email.get() == "":
            messagebox.showerror("erreur!!!", "champ vide", parent=self.root1)
        else:
            generate_data(self.nom.get(),
                          self.prenom.get(),
                          self.email.get(),
                          self.phone.get(),
                          self.dep.get(),self.photo.get(),self.id.get(),root=self.root1, table=self.staff_table)

    def generate(self):
        if self.id.get() == "":
            messagebox.showerror("erreur!!!", "aucun utilisateur selectionné", parent=self.master)
        else:
            generate_data(self.nom.get(),
                          self.prenom.get(),
                          self.email.get(),
                          self.phone.get(),
                          self.dep.get(),self.photo.get(),self.id.get(),root=self.master, table=self.staff_table)

    def get_cursor_focus(self, event=""):
        cursor_focus = self.staff_table.focus()
        content = self.staff_table.item(cursor_focus)
        res = content["values"]

        self.id.set(res[0])
        self.nom.set(res[1])
        self.prenom.set(res[2])
        self.email.set(res[3])
        self.phone.set(res[4])
        self.dep.set(res[6])
        self.photo.set(res[7])

    def back(self):
        self.master.destroy()


if __name__ == "__main__":
    root = CTk()
    obj = Staff(root)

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
