from connection import make_connection

def make_query_1(keyword):
    connection = make_connection()
    my_cursor = connection.cursor()

    my_cursor.execute("SELECT id, institution, city, course, district, telephone, email FROM courses WHERE institution LIKE CONCAT('%', %s, '%')LIMIT 50;", (keyword,))
    cur = my_cursor.fetchall()

    for row in cur:
        print(row)

    my_cursor.close()
    connection.close()

# make_query_1("יאיר אסודי מקצועות המים הצלה")


def make_query_2(keyword):
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT id, institution, city, course, district, telephone, email FROM courses WHERE course LIKE CONCAT('%', %s, '%')LIMIT 50;", (keyword,))
    cur = cursor.fetchall()

    for row in cur:
        print(row)

    cursor.close()
    connection.close()

# make_query_2("הצלה")


def make_query_3():
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT course, COUNT(*) AS num FROM courses GROUP BY course ORDER BY num DESC LIMIT 1;")
    cur_1 = cursor.fetchall()
    print(cur_1)
    cursor.execute("SELECT course, COUNT(*) AS num FROM courses GROUP BY course ORDER BY num LIMIT 1;")
    cur_2 = cursor.fetchall()
    print(cur_2)


    cursor.close()
    connection.close()

# make_query_3()


def make_query_4():
    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT district, COUNT(*) AS num_courses FROM courses GROUP BY district ORDER BY num_courses DESC;")
    cur = cursor.fetchall()

    for row in cur:
        print(row)

    cursor.close()
    connection.close()

# make_query_4()


def make_query_5():

    user_query = input("please enter your query: ")
    while user_query != "SELECT":
        print("please enter good query")
        user_query = input("please enter your query: ")

    connection = make_connection()
    cursor = connection.cursor()

    cursor.execute(f"{user_query}")
    cur = cursor.fetchall()

    for row in cur:
        print(row)

    cursor.close()
    connection.close()

make_query_5()