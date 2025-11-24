from soldier_courses_explorer.db.load_csv import open_the_csv
from soldier_courses_explorer.db.queries import search_by_institution, search_by_course, get_most_common_course, get_least_common_course, get_course_count_per_district, run_free_query

def start_the_app():

    while True:

        user_choice = int (input("1: Load CSV into DB\n"
                                 "2: Search records by institution name\n"
                                 "3: Search records by course name\n"
                                 "4: Find most/least common course\n"
                                 "5: Show course count per district\n"
                                 "6: Free SQL query\n"
                                 "7: Exit \n"
                                 ""))

        match user_choice:
            case 1:
                open_the_csv()
            case 2:
                user_input = input("please write your query word: ")
                search_by_institution(user_input)
            case 3:
                user_input = input("please write your query word: ")
                search_by_course(user_input)
            case 4:
                get_most_common_course()
                get_least_common_course()
            case 5:
                get_course_count_per_district()
            case 6:
                run_free_query()
            case 7:
                break