import pandas as pd
import sqlite3

con = sqlite3.connect("database.db")
cur = con.cursor()
#There are 2 ways to convert and sql database to csv or excel the shortest is :
df = pd.read_sql_query("SELECT * FROM 'ips' ORDER BY asn", con) # In this method we need NOT the 'cur.fetchall()'
df.to_csv("database1.csv", index=False) # This is how to save it to csv
df.to_excel("database1.xlsx", index=False) # This is how to save it to excel

# ANOTHER WAY IS BELOW: HERE WE SIMPLY  CONVERT TO DATAFRAME, and then create the header, pass it
# inside the DataFrame and save the file
cur.execute("SELECT * FROM 'ips' ORDER BY asn")
database = cur.fetchall()
headers = ["address", "domain", "asn"]
df = pd.DataFrame(database, columns=headers)
df.to_csv("database2.csv", index=False) # This is how to save it to csv
df.to_excel("database2.xlsx", index=False) # This is how to save it to excel
