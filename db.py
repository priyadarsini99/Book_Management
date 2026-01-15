import pymysql

conn = pymysql.connect(
    host ='sql12.freesqldatabase.com',
    database='sql12808216',
    user='sql12808216',
    password='LQrrdNVRsm',
    charset='utf8mb4',
    cursorclass=pymysql.cursors.DictCursor
)

cursor = conn.cursor()

# TEMPORARY: Delete the old table first
drop_query = "DROP TABLE IF EXISTS book"
cursor.execute(drop_query)
cursor = conn.cursor()
sql_query = """ CREATE TABLE book (
    id integer PRIMARY KEY AUTO_INCREMENT,
    author text NOT NULL,
    language text NOT NULL,
    title text NOT NULL
)"""

cursor.execute(sql_query)
conn.commit()
conn.close()