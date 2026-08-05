from sqlite3 import *

class database:
    def __init__(self,db):
        self.con = connect(db)
        self.cur = self.con.cursor()
        self.cur.execute('create table if not exists info(id integer primary key,name text,lname text,name_course text,password text)')
        self.con.commit()
        pass
    
    def insert(self,name,lname,name_course,password):
        self.cur.execute('insert into info values (null,?,?,?,?)',(name,lname,name_course,password))
        self.con.commit()
        pass

    def see_all(self):
        self.cur.execute('select * from info')
        return self.cur.fetchall()

    def delete(self,id):
        self.cur.execute('delete from info where id =?',(id,))
        self.con.commit()    
     
    def check_password(self):
        self.cur.execute('select password from info')
        result = self.cur.fetchall()
        return result
    
db = database('d:/mmd/database14.db')