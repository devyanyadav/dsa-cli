import sqlite3 




def init_db(): 
    conn = sqlite3.connect("tracker.db")
    cursor = conn.cursor()

    cursor.execute("""CREATE TABLE IF NOT EXISTS problems(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT NOT NULL, 
                   date TEXT NOT NULL,
                   topic TEXT DEFAULT 'general',
                   complexity TEXT DEFAULT 'unknown', 
                   difficulty TEXT DEFAULT 'medium', 
                   solved TEXT DEFAULT 1  )""")
    conn.commit() 
    conn.close()


def get_db():
    conn = sqlite3.connect("tracker.db")
    cursor = conn.cursor()
    return conn, cursor



def save(name,date,topic='general',complexity='unknown',difficulty='medium',solved=1): 
    conn,cursor = get_db()
    cursor.execute("""INSERT INTO problems(name,date,topic,complexity,difficulty,solved) VALUES(?,?,?,?,?,?) """
                   ,(name,date,topic,complexity,difficulty,solved))

    conn.commit()
    conn.close()

def id_search() : 
    conn,cursor = get_db() 
    cursor.execute("SELECT id,name FROM problems")
    result = cursor.fetchall()
    conn.close()
    if not result : 
        return 0 
    if result : 
        return result 
    
def id_check(id): 
    conn,cursor = get_db() 
    cursor.execute("SELECT id FROM problems WHERE id = ?",(id,))
    if not cursor.fetchall(): 
        return False 
    conn.close()
    return True
    
def update(id,):
    conn,cursor = get_db() 
    cursor.execute("UPDATE problems SET solved = 1-solved WHERE id = ?",(id,))
    conn.commit()
    conn.close()

def delete(id): 
    conn,cursor = get_db() 
    cursor.execute("DELETE FROM problems WHERE id = ?",(id,))
    conn.commit()
    conn.close()




def check_name(name): 
    conn,cursor = get_db()  
    result = cursor.execute("SELECT * FROM problems WHERE name = ?",(name,)) 
    is_there = False 
    
    if result.fetchone(): 
        is_there = True
    conn.commit()
    conn.close()
    return is_there  



def filter_by_date(date): 
    conn,cursor = get_db()
    cursor.execute("SELECT id,name,date,topic,complexity,difficulty FROM problems WHERE date >= DATE('now',?)",(f'-{date} days',))
    result = cursor.fetchall()
    conn.close()
    return result 


def filter_by_difficulty(difficulty): 
    conn,cursor = get_db() 
    cursor.execute("SELECT id,name,date,topic,complexity FROM problems WHERE difficulty = ?",(difficulty,))
    result = cursor.fetchall() 
    conn.close() 
    if result : 
        return result 
    else : 
        return 0 


def filter_by_topic(topic): 
    conn,cursor = get_db() 
    cursor.execute("SELECT id,name,date,complexity,difficulty FROM problems WHERE topic = ?",(topic,))
    result = cursor.fetchall() 
    conn.close() 
    if result : 
        return result 
    else : 
        return 0 
    

def filter_solved(filter_base) : 
    conn,cursor = get_db() 
    cursor.execute("SELECT id,name,date,complexity,difficulty,topic FROM problems WHERE solved = ?",(filter_base,))
    result = cursor.fetchall() 
    conn.close() 
    if result : 
        return result 
    else : 
        return 0

def total(type):
    conn,cursor = get_db() 
    if type=="solved" : 
        cursor.execute("SELECT COUNT(*) FROM problems WHERE SOLVED=1")
    elif type=="not_solved" : 
        cursor.execute("SELECT COUNT(*) FROM problems WHERE solved =0")
    elif type=="all" : 
        cursor.execute("SELECT COUNT(*) FROM problems WHERE solved=0 OR solved=1")
    
    count = cursor.fetchone()
    conn.close() 
    if count : 
        return count[0] 
    else : 
        return 0 


def show_topic(): 
    conn,cursor = get_db() 
    cursor.execute("SELECT topic, COUNT(*) FROM problems GROUP BY topic")
    result = cursor.fetchall() 
    conn.close() 
    return result 

def show_difficulty(): 
    conn,cursor = get_db() 
    cursor.execute("SELECT difficulty, COUNT(*) FROM problems GROUP BY difficulty")
    result = cursor.fetchall() 
    conn.close() 
    return result 
