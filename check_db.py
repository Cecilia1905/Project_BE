# check_db.py
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

DBURL = os.getenv("DATABASE_URL")
# parse simple: mysql+mysqlconnector://user:pass@host:port/dbname
import re
m = re.match(r'mysql\+mysqlconnector://([^:]+):([^@]*)@([^:]+):(\d+)/(.+)', DBURL)
if not m:
    print("DATABASE_URL tidak dalam format yang diharapkan:", DBURL)
    raise SystemExit(1)

user, pwd, host, port, db = m.groups()
print("Connecting with:", user, "@", host, "port", port, "db", db)

conn = mysql.connector.connect(user=user, password=pwd, host=host, port=port, database=db)
cursor = conn.cursor()
table = os.getenv("TABLE_NAME", "biofarmaka_clean")
cursor.execute(f"SHOW COLUMNS FROM `{table}`;")
cols = cursor.fetchall()
print(f"\nColumns in table `{table}`:")
for c in cols:
    print(" -", c[0], "(" + c[1] + ")")
cursor.close()
conn.close()
