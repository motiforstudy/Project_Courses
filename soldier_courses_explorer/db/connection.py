import mysql.connector
from soldier_courses_explorer.config import get_info

def make_connection():
    cnx = mysql.connector.connect(
        user = get_info()[0],
        password = get_info()[1],
        host = get_info()[2],
        database = get_info()[3]
    )
    return cnx