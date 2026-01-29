from tkinter import *
from tkinter import messagebox


#def koszones():
#    print("Hello is a salutation or greeting in the English language. It is first attested in writing from 1826.")
#   print("Viszlát")

def doga():
    z = messagebox.showinfo("12 I-P", "GOAT")

root = Tk()

Feri = Button(root, text="FERI", command = doga())
Laci = Button(root, text="LACI", command = doga())
Sanyi = Button(root, text="SANYI", command = doga())
Feri.place(x = 50, y =50)
Sanyi.place(x = 100, y =100)
Laci.place(x = 150, y =150)



#koszones()
root.mainloop()
