from soldier_courses_explorer.db.connection import make_connection

def search_by_institution(keyword):
    connection = make_connection()
    my_cursor = connection.cursor()

    my_cursor.execute("SELECT id, institution, city, course, district, telephone, email FROM courses WHERE institution LIKE CONCAT('%', %s, '%')LIMIT 50;", (keyword,))
    cur = my_cursor.fetchall()

    for row in cur:
        print(row)

    my_cursor.close()
    connection.close()


def search_by_course(keyword):
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT id, institution, city, course, district, telephone, email FROM courses WHERE course LIKE CONCAT('%', %s, '%')LIMIT 50;", (keyword,))
    cur = cursor.fetchall()

    for row in cur:
        print(row)

    cursor.close()
    connection.close()


def get_most_common_course():
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT course, COUNT(*) AS num FROM courses GROUP BY course ORDER BY num DESC LIMIT 1;")

    cur_2 = cursor.fetchall()
    print(cur_2)

    cursor.close()
    connection.close()


def get_least_common_course():
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT course, COUNT(*) AS num FROM courses GROUP BY course ORDER BY num LIMIT 1;")

    cur_1 = cursor.fetchall()
    print(cur_1)

    cursor.close()
    connection.close()


def get_course_count_per_district():
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT district, COUNT(*) AS num_courses FROM courses GROUP BY district ORDER BY num_courses DESC;")
    cur = cursor.fetchall()

    for row in cur:
        print(row)

    cursor.close()
    connection.close()


def run_free_query():

    user_query = input("please enter your query: ")
    the_start_of_user_input = user_query[:6]
    while (the_start_of_user_input != "SELECT") and (the_start_of_user_input != "select"):
        print("please enter good query that start with SELECT")
        user_query = input("please enter your query: ")
        the_start_of_user_input = user_query[:6]

    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute(user_query)
    cur = cursor.fetchall()

    for row in cur:
        print(row)

    cursor.close()
    connection.close()