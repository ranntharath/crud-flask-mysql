import pymysql
def get_db():
    cursor = pymysql.connect(
        host="localhost",
        user="root",
        passwd="",
        database="flask_mysql",
        cursorclass=pymysql.cursors.DictCursor
    )
    return cursor
