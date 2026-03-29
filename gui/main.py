import tkinter as tk
from tkinter import ttk
import sqlite3
from tkinter import messagebox

conn=sqlite3.connect('Database/database.sqlite3')
myCursor=conn.cursor()



app=tk.Tk()
app.title("New Form Dispaly App")
app.geometry("1200x800")


nlabel = tk.Label(app,text="Name")
nlabel.grid(row=0,column=0)
name = tk.Entry(app)
name.grid(row=0,column=1)

elabel = tk.Label(app,text="Email")
elabel.grid(row=1,column=0)
email = tk.Entry(app)
email.grid(row=1,column=1)
alabel = tk.Label(app,text="Address")
alabel.grid(row=2,column=0)
address = tk.Entry(app)
address.grid(row=2,column=1)

ilabel=tk.Label(app,text="ID")
ilabel.grid(row=3,column=0)
id=tk.Entry(app)
id.grid(row=3,column=1)




def show_users():
    sql = """SELECT * FROM Student"""
    myCursor.execute(sql)
    data = myCursor.fetchall()
    
    treeview = ttk.Treeview(columns=("Name", "Email", "Address"))

    treeview.heading("#0", text="SN")
    treeview.heading("Name", text="Name")
    treeview.heading("Email", text="Email")
    treeview.heading("Address", text="Address")

    for row in data:
        treeview.insert("", tk.END, text=row[0], values=(row[1], row[2], row[3]))

    treeview.grid(row=5, column=0, columnspan=3)


def insertData():
    uname = name.get()
    uemail = email.get()
    uaddress = address.get()
    sql = """INSERT INTO Student(name,email,address) VALUES(?,?,?)"""
    myCursor.execute(sql,(uname,uemail,uaddress))
    conn.commit()
    print("Data inserted successfully")
    name.delete(0,tk.END)
    email.delete(0,tk.END)
    address.delete(0,tk.END)
    show_users()
    messagebox.showinfo("Success","Data inserted successfully")

def deleteData():
    uname = name.get()
    uemail = email.get()
    uaddress = address.get()
    sql="""
    delete from Student where name=? and email=? and address=?"""
    myCursor.execute(sql,(uname,uemail,uaddress))
    conn.commit()
    print("Data deleted successfully")
    name.delete(0,tk.END)
    email.delete(0,tk.END)
    address.delete(0,tk.END)
    show_users()
    messagebox.showinfo("Success","Data deleted successfully")

def updateData():
    uid=id.get()
    uname = name.get()
    uemail = email.get()
    uaddress = address.get()
    sql="""
        update Student set name=?, email=?, address=? where id=?
        """
    myCursor.execute(sql,(uname,uemail,uaddress,uid))
    conn.commit()

    print("Data Update successfully")
    name.delete(0,tk.END)
    email.delete(0,tk.END)
    address.delete(0,tk.END)
    id.delete(0,tk.END)
    show_users()
    messagebox.showinfo("Success","Data deleted successfully")

    


    


button = tk.Button(app,text="Add Record",command=insertData)
button.grid(row=4,column=1)

button=tk.Button(app,text="Delete Record", command=deleteData)
button.grid(row=4,column=2)

button=tk.Button(app,text="Update Record", command=updateData)
button.grid(row=4,column=3)


show_users()







app.mainloop()