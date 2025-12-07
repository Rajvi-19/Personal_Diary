from tkinter import *
from tkinter import filedialog as fd
from tkinter import messagebox as ms
from datetime import datetime as dt
import os

def Notepad(username=None):
    root = Tk()
    root.geometry('1200x600')
    root.title("Untitled - Diary")
    file = None
    
    def New_file():

        global file

        root.title("Untitled - Diary")
        file = None
        text_area.delete(1.0,END)

    def open_file():

        global file
        
        if username:         
            dir_path = os.path.join("C:\diary_users",username)
            file = fd.askopenfilename(initialdir=dir_path,defaultextension=".txt", filetypes=[("All Files","*.*"),("Text Documents", "*.txt")])
        else:
            file = fd.askopenfilename(defaultextension=".txt", filetypes=[("All Files","*.*"),("Text Documents", "*.txt")])
        

        if file == "":
            file = None
        else:
            root.title(os.path.basename(file) + "- Diary") 
            text_area.delete(1.0,END)
            f = open(file,"r")
            text_area.insert(1.0,f.read())
            f.close()

    def saveas_file():

        global file

        if username:
            dir_path = os.path.join("C:\diary_users",username)
            new_file = fd.asksaveasfilename(initialdir=dir_path,
                defaultextension=".txt",
                filetypes=[("Text Files", ".txt"), ("All Files", ".*")]
            )
            
        else:
            new_file = fd.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text Files", ".txt"), ("All Files", ".*")]
            )
            
        if new_file:  # If the user provides a file name
            file = new_file
            root.title(os.path.basename(file) + "- Diary")
            with open(file, "w") as file:
                file.write(text_area.get(1.0, END))  # Save the content

    def save_file():

        global file

        if file:  # If a file is already open
            with open(file, "w") as file:
                file.write(text_area.get(1.0, END))  # Save the content
        
        else:  # If no file is open, call Save As
            saveas_file()

    def exit():

        alert = Toplevel()
        alert.title("Diary")
        alert.geometry("400x100")
        alert.maxsize(400,100)
        alert.minsize(400,100)
        alert.configure(background="Skyblue")

        def cancel():
            alert.destroy()
            return
        def  dont_save():
            alert.destroy()
            root.destroy()
        def save():
            save_file()
            alert.destroy()
            root.destroy()

        Label(alert,text="Do you want to save changes to Untitled ??",background='Skyblue',font="Lucida 11 bold",padx=40).grid(columnspan=4)
        Button(alert,text="Cancel",command=cancel,padx=10,background='white').grid(row=1,column=3,columnspan=1,pady=20)
        Button(alert,text="Save",command=save,padx=20,background='white').grid(row=1,column=2,columnspan=1,pady=20)
        Button(alert,text="Don't Save",command=dont_save,padx=10,background='white').grid(row=1,column=1,columnspan=1,pady=20)

        alert.mainloop()

    def undo():

        text_area.edit_undo()

    def redo():

        text_area.edit_redo()

    def cut():

        text_area.event_generate(("<<Cut>>"))

    def copy():

        text_area.event_generate(("<<Copy>>"))

    def paste():

        text_area.event_generate(("<<Paste>>"))   

    def date_time():

        date = (dt.now()).strftime("%d/%m/%y, %H:%M:%S")
        text_area.insert(END,date+"\n\n")
        text_area.focus_set()

    def info():

        ms.showinfo("It's a Diary!!")

    def close():

        exit()  

    #text area
    root.rowconfigure(0,weight=1)
    root.columnconfigure(0,weight=1)

    text_area = Text(root,wrap="word",undo=True,width=40,height=10)
    text_area.pack(expand=True,fill=BOTH)

    #menu
    menubar = Menu(root)

    file = Menu(menubar)
    menubar.add_cascade(label="File",menu=file)
    file.add_command(label='New',command=New_file)
    file.add_command(label='Open',command=open_file)
    file.add_command(label='SaveAs',command=saveas_file)
    file.add_command(label='Save',command=save_file)

    file.add_separator()
    file.add_command(label='Exit',command=exit)

    edit = Menu(menubar)
    menubar.add_cascade(label="Edit",menu=edit)
    edit.add_command(label='Undo',command=undo)
    edit.add_command(label='Redo',command=redo)
    edit.add_separator()
    edit.add_command(label='Paste',command=paste)
    edit.add_command(label='Copy',command=copy)
    edit.add_command(label='Cut',command=cut)
    edit.add_separator()
    edit.add_command(label='Date/Time',command=date_time)

    help = Menu(menubar)
    menubar.add_cascade(label="Help",menu=help)
    help.add_command(label='info',command=info)

    root.config(menu=menubar)

    #scroller
    scroll = Scrollbar(text_area)
    scroll.pack(side=RIGHT, fill=Y)
    scroll.config(command=text_area.yview)
    text_area.config(yscrollcommand=scroll.set)

    #cross
    root.protocol("WM_DELETE_WINDOW",close)



    root.mainloop()

if __name__ == '__main__':
    Notepad()