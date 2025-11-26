from tkinter import *

window = Tk()

window.title("Temprature Converter")

window.geometry("600x700")

window.config(background ="grey")
def celcius_farenheit():
    celcius = int(converter_entry.get())
    farenheit = celcius*(9/5)+32
    Display.config(text=" The temprature in farenheit is"+str(farenheit))
heading = Label(window,text ="Celcius to Farenheit Converter",bg = "white",font = ("arial",22))
heading.place(x = 79,y = 50)


converter = Label(window,text = "Enter Temp in celcius", bg = "white",font = ("arial",17))
converter.place(x = 55,y = 190)
converter_entry = Entry(window,width = 40)
converter_entry.place(x = 280, y = 200 )


convert_button = Button(window,text = "convert",command= celcius_farenheit)
convert_button.place(x = 350, y = 240)




Display = Label(window,bg = "white",font = ("arial",17))
Display.place(x = 100,y = 280)


















window.mainloop()
