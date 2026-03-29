import sqlite3
conn=sqlite3.connect('Database/database.sqlite3')
myCursor=conn.cursor()


def Student():
    sql="""
        CREATE  TABLE IF NOT EXISTS student(    
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        address TEXT NOT NULL

        )
        
"""
    myCursor.execute(sql)
    print("Table sucessfully created")
Student()

def Users():
    sql="""
    create table if not exists user(
    id integer primary key autoincrement,
    name text not null,
    gender text unique not null,
    phone int,
    address text not null
    )

"""
    myCursor.execute(sql)
    print("User Table sucessfully created")
Users()


def news():
    sql="""
        create table if not exists news(
        id integer primary key autoincrement,
        title text not null,
        description text not null,
        author text not null,
        publish_date date
        )
"""
    myCursor.execute(sql)
    print("News Table sucessfully created")
news()


