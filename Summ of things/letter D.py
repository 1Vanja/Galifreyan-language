from tkinter import *
import math

wind = Tk()
wind.title("Galifrey")
wind.geometry("500x500")
xmax = 500
ymax = 500
canvas = Canvas(bg="white", width = xmax, height = ymax)
canvas.pack(anchor=CENTER, expand=1)

n = 4
for i in range(n):
    diapoz = 360 / n
    star = 270 - (diapoz/2) + diapoz * (i-1)
    canvas.create_arc(10,10, xmax-10, ymax-10, start = star, extent = diapoz, style="arc") #creates part of outer circle
    r = xmax / 2 - 50
    x1 = math.sin(math.radians(diapoz * (i))) * (-r)
    y1 = math.cos(math.radians(diapoz * (i))) * (r)
    centr = (xmax / 2)
    canvas.create_oval(centr + x1 - 30,centr + y1 - 30,centr + x1 + 30,centr + y1 + 30) #creates circle in inner circle



wind.mainloop()