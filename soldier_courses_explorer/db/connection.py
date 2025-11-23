import mysql.connector

def make_connection():
    cnx = mysql.connector.connect(
        user = "root", password = "", host = "127.0.0.1", database = "soldier_courses_db"
    )
    return cnx