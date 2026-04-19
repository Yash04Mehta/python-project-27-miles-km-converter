from tkinter import *

def button_clicked():
    new_text = int(input.get())
    km = new_text * 1.60934
    km = round(km, 2)
    l4.config(text=str(km))

window = Tk()
window.title("Mile to Km converter")
window.minsize(width=500, height=300)
window.config(padx=20, pady=20)

#Label
l1 = Label(text="is equal to ", font=("Arial", 18, "bold"))
l1.grid(column=0, row=1)
l1.config(padx=20, pady=20)

l2 = Label(text="Miles ", font=("Arial", 18, "bold"))
l2.grid(column=2, row=0)
l2.config(padx=20, pady=20)

l3 = Label(text="Km ", font=("Arial", 18, "bold"))
l3.grid(column=2, row=1)
l3.config(padx=20, pady=20)

l4 = Label(text="0 ", font=("Arial", 18, "bold"))
l4.grid(column=1, row=1)
l4.config(padx=20, pady=20)

#Button
button = Button(text="Calculate", command=button_clicked)
button.grid(column=1, row=2)

#Entry
input = Entry(width=10)
print(input.get())
input.grid(column=1, row=0)









window.mainloop()