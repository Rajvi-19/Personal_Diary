from tkinter import *
from tkinter import messagebox as ms
from pickle import dump,load
import os
from notepad import Notepad
from mood import mood_tracker

login_window = Tk()
login_window.title("Login")
login_window.geometry('280x260')
login_window.minsize(280,260)
login_window.maxsize(280,260)
login_window.configure(background="Skyblue")


photo = PhotoImage(file='img.png')
login_window.iconphoto(False,photo)
#login
def login():

    login_usr = log_usr.get()
    login_passwd = log_passwd.get()
    if login_usr == "" or login_passwd == "":
        ms.showerror("Error","All fields are required...")
        return
    try:
        with open ("C:\password\diary_passwd.ri", "rb") as file:
            data = load(file)
        
        if login_usr not in data:
            ms.showerror("Error","Please Signup...")
            create_acc()
        elif (login_usr in data) and (data[login_usr] != login_passwd):
            ms.showerror("Error","password doesn't match...")
        else:
            #write diary
            Notepad(login_usr)
            #mood tracker
            mood_tracker(login_usr)

    except FileNotFoundError:
        ms.showerror("Error","Please Signup...")
        create_acc()

    
#create acc
def create_acc():

    signup_window = Toplevel()
    signup_window.title("Signup")
    signup_window.geometry('280x260')
    signup_window.configure(background="Skyblue")

    photo = PhotoImage(file='img.png')
    signup_window.iconphoto(False,photo)

    def signup():

        usr = username.get()
        passwd = password.get()
        re_passwd = reenter.get()

        if passwd != re_passwd :
            ms.showerror('Error!','Passwords does not match...')
        elif os.path.exists(os.path.join("C:\diary_users", usr)):#check in passwd file would be better
            ms.showerror('Error!','User already exist...')
        else: 
            try:
                folder_path = os.path.join("C:\diary_users",usr)
                print(f"Creating directory: {folder_path}") 
                os.makedirs(folder_path, exist_ok=True) 
                os.makedirs("C:\password", exist_ok=True)#passwd file

                passwdfile_path ="C:\password\diary_passwd.ri"

                try: 
                    with open(passwdfile_path, "rb") as file: 
                        data = load(file) 
                    data[usr] = passwd 
                    with open(passwdfile_path, "wb") as file: 
                        dump(data, file) 
                    ms.showinfo('Success', 'You have signed up. Please log in...') 

                #file not found
                except FileNotFoundError: 
                    data = {} 
                    data[usr] = passwd 
                    with open(passwdfile_path, "wb") as file: 
                        dump(data, file) 
                ms.showinfo('Success', 'You have signed up. Please log in...') 
                signup_window.destroy() 

            except OSError as e: 
                ms.showerror('Error', f"Error creating directory: {e}")
    #signup

    Label(signup_window,text='username:',background='skyblue').grid(row=0,column=0,pady=10,padx=20)
    Label(signup_window,text='password:',background='skyblue').grid(row=1,column=0,pady=10,padx=20)
    Label(signup_window,text='Re-Enter:',background='skyblue').grid(row=2,column=0,pady=10,padx=20)

    username = StringVar()
    password = StringVar()
    reenter = StringVar()

    Entry(signup_window,textvariable=username,border=0).grid(row=0,column=1)
    Entry(signup_window,textvariable=password,show="*",border=0).grid(row=1,column=1)
    Entry(signup_window,textvariable=reenter,show="*",border=0).grid(row=2,column=1)

    Button(signup_window,text="Signup",background='white',font='Lucida 10 bold',padx=20,pady=2,border=0,command=signup).grid(row=4,columnspan=2)

    signup_window.mainloop()


#login
Label(login_window,text='username:',background='skyblue',font='Lucida 10 bold').grid(row=0,column=0,pady=30)
Label(login_window,text='password:',background='skyblue',font='Lucida 10 bold').grid(row=1,column=0,pady=2)
Label(login_window,text="If not have account?",background='skyblue',font='Lucida 10 bold').grid(row=2,padx=5,pady=5,columnspan=1)

log_usr = StringVar()
log_passwd = StringVar()

Entry(login_window,textvariable=log_usr,border=0).grid(row=0,column=1)
Entry(login_window,textvariable=log_passwd,show="*",border=0).grid(row=1,column=1)

Button(login_window,text="Signup",fg='darkblue',border=0,background='skyblue',command=create_acc).grid(row=2,column=1,padx=10)
Button(login_window,text="Login",background='white',font='Lucida 10 bold',command=login,padx=20,pady=2,border=0).grid(row=3,columnspan=2,pady=20)



login_window.mainloop()