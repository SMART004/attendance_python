from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from customtkinter import *
import customtkinter
from backend.api import fetch_data, reject_holidays, accepted_holidays, fetch_data_conge


# color
# green = #31dd4e
# red = (#ee4029)

class Holidays:
    def __init__(self, master):
        self.master = master
        self.master.geometry("1330x695+0+0")
        self.master.title("ChronoMaster")
        self.master.resizable(False, False)
        self.master.iconbitmap("assets/logo1.ico")
        #self.master.config(bg="#004")

        # ============ var =========
        self.userID = StringVar()
        self.id = StringVar()
        self.holy = StringVar()

        bg = Image.open("assets/background.png")
        #bg = bg.resize((1330, 100))
        self.bg = CTkImage(bg, size=(1330, 100))

        bg_img = CTkLabel(self.master, image=self.bg, width=1330, height=100, text=None)
        bg_img.place(x=0, y=0)

        """bar_label = Label(bg_img, bg="white")
        bar_label.place(x=0, y=90, width=1330, height=50)"""

        # title
        title_label = CTkLabel(self.master, text="GESTION DES CONGES", font=("times new roman", 35, "bold"),
                               text_color="#31dd4e", width=1330, height=50)
        title_label.place(x=0, y=100)

        ret = Image.open("assets/annuler.png")
        #ret = ret.resize((50, 45))
        self.btn = CTkImage(ret, size=(50, 45))
        returnbtn = CTkButton(title_label, command=self.back, image=self.btn, bg_color="transparent", fg_color="transparent",
                              text=None, width=50, height=45, hover=False)
        returnbtn.place(x=10, y=0)

        # frame
        main_frame = CTkFrame(self.master, width=1330, height=450)
        main_frame.place(x=0, y=155)

        # image left
        leftimg = Image.open("assets/partners.png")
        self.img = CTkImage(leftimg, size=(120, 400))
        frame_img = CTkLabel(main_frame, image=self.img, width=120, height=400, text=None)
        frame_img.place(x=0, y=30)


        # table
        table_frame = Frame(main_frame)
        table_frame.place(x=150, y=40, width=1150, height=400)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.holidays_table = ttk.Treeview(table_frame, columns=(
            "holyID", "userID", "nom", "prenom", "dep", "date_in", "date_out", "statut", "type"), xscrollcommand=scroll_x.set,
                                        yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.holidays_table.xview)
        scroll_y.config(command=self.holidays_table.yview)

        self.holidays_table.heading("holyID", text="Id")
        self.holidays_table.heading("userID", text="userID")
        self.holidays_table.heading("nom", text="Nom")
        self.holidays_table.heading("prenom", text="Prenom")
        self.holidays_table.heading("dep", text="Département")
        self.holidays_table.heading("date_in", text="Date de début")
        self.holidays_table.heading("date_out", text="Date de fin")
        self.holidays_table.heading("statut", text="approuvé/rejeté")
        self.holidays_table.heading("type", text="type de congé")
        self.holidays_table["show"] = "headings"

        self.holidays_table.column("holyID", width=50)
        self.holidays_table.column("userID", width=50)
        self.holidays_table.column("nom", width=100)
        self.holidays_table.column("prenom", width=100)
        self.holidays_table.column("dep", width=100)
        self.holidays_table.column("date_in", width=100)
        self.holidays_table.column("date_out", width=100)
        self.holidays_table.column("statut", width=100)
        self.holidays_table.column("type", width=100)

        self.holidays_table.pack(fill=BOTH, expand=1)
        self.holidays_table.bind('<ButtonRelease>', self.get_cursor_focus)
        fetch_data_conge(self.holidays_table)

        accept_btn = CTkButton(self.master, text="Approuver",
                          font=("times new roman", 13, "bold"), command=self.approbation,
                               cursor="hand2", width=250, height=40)
        accept_btn.place(x=200, y=620)

        reject_btn = CTkButton(self.master, text="Rejeter",
                            font=("times new roman", 13, "bold"), command=self.reject,
                               cursor="hand2", width=250, height=40)
        reject_btn.place(x=1000, y=620)

    def approbation(self):
        if self.id.get() == "":
            messagebox.showerror("Erreur", "aucun identifiant selectionné", parent= self.master)
        else:
            accepted_holidays(self.id.get(), self.holidays_table, self.master)
            self.id.set("")

    def reject(self):
        if self.id.get() == "":
            messagebox.showerror("Erreur", "aucun identifiant selectionné", parent=self.master)
        else:
            reject_holidays(self.id.get(), self.holidays_table, self.master)
            self.id.set("")

    def get_cursor_focus(self, event=""):
        cursor_focus = self.holidays_table.focus()
        content = self.holidays_table.item(cursor_focus)
        res = content["values"]

        self.id.set(res[0])
        self.userID.set(res[1])
        self.holy.set(res[3])

    def back(self):
        self.master.destroy()


if __name__ == "__main__":
    root = CTk()
    obj = Holidays(root)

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
