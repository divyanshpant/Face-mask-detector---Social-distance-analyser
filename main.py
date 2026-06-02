import os 
from tkinter import *
import tkinter.font as font
import tkinter as tk
master = Tk()
master.title('Project')
master.geometry("1280x720")
bg = PhotoImage(file="HomePage.png")
my_label= Label(master, image=bg)
my_label.place(x=0, y=0, relwidth=1, relheight=1)
myFont = font.Font(family='Helvetica')


def callback():
    os.system('social_distance.py')
b1 =Button(
    master,
    text="Social Distancing Analyser",
    width=30,
    height=3,
    relief="sunken",
    bg="#9999ff",
    fg="black",
    command=callback)
b1['font'] = myFont
b1.pack()
b1.place(x=240, y=250)

def callback1():
    os.system('detect_mask_video.py')
b2 = Button(
    master,
    text="Face Mask Detector",
    width=30,
    height=3,
    relief="sunken",
    bg="#9999ff",
    fg="black",
    command=callback1)
b2['font'] = myFont
b2.pack()
b2.place(x=740, y=250)
mainloop()