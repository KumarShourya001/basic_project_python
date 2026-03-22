from tkinter import *
root = Tk()
root.title("Welcome")
root.geometry('350x200')#widthxheight


def clicked():
    res="you wrote" + " " +text.get()
    lbl.configure(text = res)


menu=Menu(root)#creates a menue bar
item = Menu(menu) #creates a submenue 
item.add_command(label ='New',command=clicked)#add a clickable item called new in items
menu.add_cascade(label='file',menu=item)#adds item to main menue bar
root.config(menu=menu)



lbl=Label(root,text="Why are u here ?")
lbl.grid()
text =Entry(root,width=10)
text.grid(column=1,row=0)



btn=Button(root,text="click me",fg='red',command=clicked)
btn.grid(column=2,row=0)

root.mainloop()
