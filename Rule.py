from tkinter import *
from tkinter import ttk, messagebox
import customtkinter
from customtkinter import *
from PIL import Image, ImageTk


# color
# green = #31dd4e
# red = (#ee4029)

class Rule:
    def __init__(self, master):
        self.master = master
        self.master.geometry("1330x695+0+0")
        self.master.title("AppAssidu")
        self.master.resizable(False, False)
        self.master.iconbitmap("assets/logo1.ico")
        #self.master.config(bg="#004")

        # ============ var =========
        self.userID = StringVar()
        self.id = StringVar()
        self.holy = StringVar()

        bg = Image.open("assets/background.png")
        # bg = bg.resize((1330, 100))
        self.bg = CTkImage(bg, size=(1330, 100))

        bg_img = CTkLabel(self.master, image=self.bg, width=1330, height=100, text=None)
        bg_img.place(x=0, y=0)

        """bar_label = Label(bg_img, bg="white")
        bar_label.place(x=0, y=90, width=1330, height=50)"""

        # title
        title_label = CTkLabel(self.master, text="POLITIQUE D'ASSIDUITE", font=("times new roman", 35, "bold"), text_color="#31dd4e"
                               , width=1330, height=50)
        title_label.place(x=0, y=100)

        ret = Image.open("assets/annuler.png")
        # ret = ret.resize((50, 45))
        self.btn = CTkImage(ret, size=(50, 45))
        returnbtn = CTkButton(title_label, command=self.back, image=self.btn, width=50, height=45
                              , bg_color="transparent", fg_color="transparent", text=None, hover=False)
        returnbtn.place(x=10, y=0)

        # frame rules
        main_frame = CTkFrame(self.master, width=1330, height=580)
        main_frame.place(x=0, y=155)

        frame = CTkFrame(main_frame, width=500, height=500)
        frame.place(x=400, y=10)

        entry_label = CTkLabel(frame, text="Heure d'arrivée:", font=("times new roman", 15, "bold"), text_color="#31dd4e")
        entry_label.place(x=10, y=100)

        List = []
        for i in range(31):
            List.append(f"{i}")

        entry_hour_combo = CTkOptionMenu(frame,
                                        values=["06", "07", "08", "09", "10"],
                                        dropdown_fg_color="black", dropdown_text_color="white", width=100)
        entry_hour_combo.place(x=150, y=100)

        """entry_hour_combo = ttk.Combobox(frame, font=("times new roman", 13, "bold"), state="readonly")
        entry_hour_combo["values"] = ("06", "07", "08", "09", "10")
        entry_hour_combo.current(0)
        entry_hour_combo.place(x=150, y=100, width=50)"""

        entry_min_combo = CTkOptionMenu(frame, values=List,
                                         dropdown_fg_color="black", dropdown_text_color="white", width=100)
        entry_min_combo.place(x=300, y=100)

        """entry_min_combo = ttk.Combobox(frame, font=("times new roman", 13, "bold"), state="readonly")
        entry_min_combo["values"] = List
        entry_min_combo.current(0)
        entry_min_combo.place(x=220, y=100, width=50)"""

        exit_label = CTkLabel(frame, text="Heure de sortie:", font=("times new roman", 15, "bold"),
                            text_color="#31dd4e")
        exit_label.place(x=10, y=200)

        exit_hour_combo = CTkOptionMenu(frame,
                                   values=["16", "17", "18", "19", "20", "21"],
                                   dropdown_fg_color="black", dropdown_text_color="white", width=100)
        exit_hour_combo.place(x=150, y=200)

        """exit_hour_combo = ttk.Combobox(frame, font=("times new roman", 13, "bold"), state="readonly")
        exit_hour_combo["values"] = ("16", "17", "18", "19", "20", "21")
        exit_hour_combo.current(0)
        exit_hour_combo.place(x=150, y=200, width=50)"""

        exit_min_combo = CTkOptionMenu(frame,
                                        values=List,
                                        dropdown_fg_color="black", dropdown_text_color="white", width=100)
        exit_min_combo.place(x=300, y=200)

        """exit_min_combo = ttk.Combobox(frame, font=("times new roman", 13, "bold"), state="readonly")
        exit_min_combo["values"] = List
        exit_min_combo.current(0)
        exit_min_combo.place(x=220, y=200, width=50)"""

        late_label = CTkLabel(frame, text="Limite nombre de retards:", font=("times new roman", 15, "bold"),
                            text_color="#31dd4e")
        late_label.place(x=10, y=300)

        late_combo = CTkOptionMenu(frame,
                                  values=["03", "04", "05", "06", "07", "08", "09", "10"],
                                  dropdown_fg_color="black", dropdown_text_color="white", width=100)
        late_combo.place(x=250, y=300)

        """late_combo = ttk.Combobox(frame, font=("times new roman", 13, "bold"), state="readonly")
        late_combo["values"] = ("03", "04", "05", "06", "07", "08", "09", "10")
        late_combo.current(0)
        late_combo.place(x=250, y=305)"""

        btn_vald = CTkButton(frame, text="Valider", font=("times new roman", 15, "bold"), width=100)
        btn_vald.place(x=200, y=450)

    def back(self):
        self.master.destroy()


if __name__ == "__main__":
    root = CTk()
    obj = Rule(root)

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
