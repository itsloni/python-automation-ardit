# Here we're going to add new data / rows to an existing SQL database table
import sqlite3

con = sqlite3.connect("database.db")
cur = con.cursor()

new_rows = [ # These new rows is equal to a list of tuples # if you want to add two rows to the database, then you add 2 tuples just like here below:
    ("101.101.017.998", "alpha.va", 392),
    ("941.031.027.972", "talpha.yr", 743)
]

cur.executemany("INSERT INTO 'ips' VALUES(?,?,?)", new_rows) #  NOTE: The question mark reps each value inside each of the tuple. 'ips' is the name of the table
con.commit() # This line is neccessary to commit and update the database with your new data

cur.execute("SELECT * FROM 'ips'")
print(cur.fetchall())
