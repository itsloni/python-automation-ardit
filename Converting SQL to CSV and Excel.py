import pandas as pd
import sqlite3

con = sqlite3.connect("database.db")
cur = con.cursor()
cur.execute("SELECT * FROM 'ips' ORDER BY asn")
print(cur.fetchall())

