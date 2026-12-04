#SQL is considered to be one of the best ways to store data. so we are gonna retrieve and the print it out with python to see.

import sqlite3
# You first establish a connection and create cursor
con = sqlite3.connect("database.db")
cur = con.cursor()

#Then you run an sql query, which is literally sql language. that the language of sql
cur.execute("SELECT * FROM 'ips' ORDER BY asn") # THE * means everything so it gave all the column headers content. the output was:
#[('456.432.101.198', 'xe.domain.le', 101), ('100.331.443.101', 'kaloca.co.sa', 125),......] see it the ip address, domain name, and asn.
# And the From is for the table name so in the database atm there is only 1 table called 'ips' and that was what it contained.
print(f"{cur.fetchall()}\n\n\n")

# The Above is how to get / extract the data from SQL. That was how to get all rows and columns by order. but then there are ways
#to only get all rows and certain columns which is shown below:

cur.execute("SELECT address, asn FROM 'ips' ORDER BY asn") # so u see we removed the * and used only the colmn headers we wanted to see it
# gave an output of [('456.432.101.198', 101), ('100.331.443.101', 125),.....] just the ip address and the asn no domain name like the one in lin 10.
print(f"{cur.fetchall()}\n\n\n")

#HOW to apply ciondition for example you want only thr rows of the table that has asn that is less than 300. you do that below:
cur.execute("SELECT * FROM 'ips' WHERE asn < 300") # so lets say we want all the columns to show so we use * and then to specify like the range of taht asn we used 'WHERE'
# and it outputed only the rows and columns with asn less than 300 here: [('100.331.443.101', 'kaloca.co.sa', 125), ('456.432.101.198', 'xe.domain.le', 101), ('103.199.187.176', 'sentinel.lao.sa', 144), ('124.506.678.989', 'claus.de.devo.li', 198)]
print(f"{cur.fetchall()}\n\n\n")

#SIMILARLY YOU can apply a condition to get lets say where asn is 144. trying to get a specific value:
cur.execute("SELECT * FROM 'ips' WHERE asn == 144") # here you see that the value extracted was only the part that had asn == 144 whichis :
# This : [('103.199.187.176', 'sentinel.lao.sa', 144)]
print(cur.fetchall()) # NOTE is you put a value for asn that does not exist in the database you get an empty list [].

# YOU CAN LIMIT THE NUMBER OF ROWS TAHT ARE DISPLAYED OR WANT displayed at a time using teh word 'LIMIT' example below:
cur.execute("SELECT * FROM 'ips' LIMIT 0,4") # only four tuples were printed in the list compared to the original number of 8
print(f"{cur.fetchall()}\n\n\n")


