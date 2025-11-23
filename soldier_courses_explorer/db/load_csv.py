import csv
from connection import make_connection


the_connection = make_connection()
cursor = the_connection.cursor()

with open("..\data\courses.csv", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)

    for row in reader:
        cursor.execute("INSERT INTO courses (institution, city, address, course,district, telephone, email)VALUES (%s, %s, %s, %s, %s, %s, %s);", row)

the_connection.commit()
cursor.close()
the_connection.close()