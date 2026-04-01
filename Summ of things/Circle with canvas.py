from tkinter import *

wind = Tk()
wind.title("Galifrey")
wind.geometry("400x400")

canvas = Canvas(bg="white", width = 400, height = 400)
canvas.pack(anchor=CENTER, expand=1)

canvas.create_oval(10,10,390,390)
for i in range(4):
    canvas.create_line(i * 100, 0, i * 100, 400)
    canvas.create_line(0, i * 100, 400, i*100)

canvas.create_arc((125, -65), (275, 85), start = 192, extent = 157, style="arc")
canvas.create_oval(150,290,250,390)
canvas.create_oval(300,235,360,295)
canvas.create_oval(300,165,360,105)
canvas.create_oval(305,130,320,145)
canvas.create_oval(320,145, 335, 160)


wind.mainloop()