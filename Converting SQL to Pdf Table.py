import tabula
import sqlite3
from fpdf import FPDF

# So basically the script below will create a pdf that contains a table containing the sql database data

con = sqlite3.connect("database.db")
cur = con.cursor()

cur.execute("PRAGMA table_info(ips)") # This is what you use to get the information of the database the thing inside
# table_info() is the name of the tabel which you must know by using a 3rd party app to see the name.
columns = cur.fetchall()
print(columns) # this then gives you : [(0, 'address', 'TEXT', 0, None, 0), (1, 'domain', 'TEXT', 0, None, 0), (2, 'asn', 'INTEGER', 0, None, 0)]

pdf = FPDF(orientation="P", unit="pt", format="A4")
pdf.add_page()

for column in columns: # We then use this to iterate over the list to get the name of the column each
    pdf.set_font(family="Times", style="B", size=14)
    pdf.cell(w=100, h=30, text=column[1], border=1)
cur.execute("SELECT * FROM 'ips' ORDER BY asn")
rows = cur.fetchall()

pdf.ln()

for row in rows:
    for element in row:
        pdf.set_font(family="Times", size=14)
        pdf.cell(w=100, h=30, text=str(element), border=1)
    pdf.ln()
pdf.output("sql-data.pdf")
