import time
from tkinter import *
from PIL import Image, ImageTk


class Splash:
    def __init__(self, master, root, x, y):
        self.master = master
        self.root = root
        self.x = x
        self.y = y
        self.master.geometry(f"550x240+{x}+{y}")

        # splashScreen
        self.master.overrideredirect(True)
        self.master.geometry(f"650x300+{self.x}+{self.y}")

        img = Image.open("assets/logo1.ico")
        img = img.resize((50, 50))
        logo = ImageTk.PhotoImage(img)
        label = Label(self.master, text=" ChronoMaster", image=logo, compound=LEFT, font=("Times Nez Roman", 30, "bold"),
                      fg="green")
        label.pack(pady=100)
        self.master.update()

    """root = Tk()
    root.withdraw()

    # splashScreen
    splash = Toplevel(background="white")
    splash.overrideredirect(True)  # retirer l'entête de la fenêtre
    x,y = centerwindows(650, 300, root)
    splash.geometry(f"650x300+{x}+{y}")

    img = Image.open("assets/logo1.ico")
    img = img.resize((50, 50))
    logo = ImageTk.PhotoImage(img)
    label = Label(splash, text=" AppAssidu", image=logo, compound=LEFT, font=("Times Nez Roman", 30, "bold"), fg="green")
    label.pack(pady=100)
    splash.update()

    time.sleep(3)

    root.deiconify()
    splash.destroy()
    root.mainloop()"""
