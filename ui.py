from tkinter import *
from tkinter import messagebox
from data_base import db


win=Tk()
win.geometry("500x280+200+100")
win.resizable(0,0)
win.title('Login form')


def see_all():
    lst_info.delete(0,END)
    x = db.see_all()
    for i in x:
        lst_info.insert(END,i)
    

def insert():
    a = ent_name.get()
    b = ent_lname.get()
    c = ent_name_course.get()
    d = ent_password.get()

    if a == '' or d == '':
        messagebox.showerror('Erorr!','name or password is empty!')
    else:
        db.insert(a,b,c,d)
        messagebox.showinfo('Succesfully !','New person aded !')
        clear()
        

def search():
    a = ent_name.get()
    b = ent_lname.get()
    c = ent_name_course.get()
    d = ent_password.get()
    x =  db.see_all()
    for i in x:
        if a == i[1] or b == i[2] or c == i[3] or d == i[4]:
            lst_info.delete(0,END)
            lst_info.insert(END,i)
        else:
            messagebox.showerror('','')

def delete():
    index = lst_info.curselection()
    if index :
        a = lst_info.get(index)
        lst_info.delete(index[0])
        db.delete(a[0])
       
       

    else:
        messagebox.showerror('Erorr !','Please select one item ')
def exit():
    x = messagebox.askyesno('Are you sure? ','You want close this app?')
    if x:
        win.destroy()

def clear():
    ent_name.delete(0,END)
    ent_lname.delete(0,END)
    ent_name_course.delete(0,END)
    ent_password.delete(0,END)
    messagebox.showinfo('Succes','All feilds are clear')
    pass

def login():
    pas = ent_login.get()
    x = db.check_password()
    for i in x:
        if pas == i[0]:
            win2 = Toplevel()
            win2.geometry('100x100+200+300')
            lbl = Label(win2,text='پنجره ورود')
            lbl.pack()
            messagebox.showinfo('succes','pass is true')
            pass
        else:
            messagebox.showerror('Eror!','Password is false')

    
########################################UI
lbl_lname = Label(win,text=" :  نام خانوادگی")
lbl_password = Label(win,text=" : رمز عبور")
lbl_name = Label(win,text=' : نام')
lbl_name_course = Label(win,text=" :  نام دوره ")
lbl_login = Label(win,text=" : رمز ورود")
lbl_password.place(x=140,y=25)
lbl_name.place(x=400,y=5)
lbl_name_course.place(x=400,y=25)
lbl_login.place(x=290,y=230)

ent_name = Entry(win)
ent_name.place(x=260,y=5)
ent_name_course = Entry(win)
ent_name_course.place(x=260,y=30)
ent_lname = Entry(win)
ent_lname.place(x=10,y=5)
ent_password = Entry(win)
ent_password.place(x=10,y=30)
ent_login = Entry(win,width=40,show='*')
ent_login.place(x=30,y=230)
lbl_lname.place(x=140,y=5)

btn_seeall = Button(win,text='مشاهده همه',width=17,command=see_all)
btn_seeall.place(x=340,y=60)
btn_insert = Button(win,text='اضافه کردن ',width=17,command=insert)
btn_insert.place(x=340,y=90)
btn_clear_entry = Button(win,text='خالی کردن ورودی ها',width=17,command=clear)
btn_clear_entry.place(x=340,y=120)
btn_delete = Button(win,text='حذف کردن',width=17,command=delete)
btn_delete.place(x=340,y=150)
btn_exit = Button(win,text='خروج',width=17,command=exit)
btn_exit.place(x=340,y=180)
btn_login = Button(win,text='ورود به سامانه',width=17,command=login)
btn_login.place(x=340,y=180)

lst_info = Listbox(width=48)
lst_info.place(x=10,y=55)

info = Scrollbar(win)
info.place(x=295,y=55 ,height=163)




#lst_info.bind('<<listboxselect>>',)





win.mainloop()