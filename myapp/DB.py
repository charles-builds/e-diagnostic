from django.db import connection

class DbConnection:
    
    def selectfullrecords(self, sql):
        with connection.cursor() as cursor:
            cursor.execute(sql)
            return cursor.fetchall()

    def selectsinglerecord(self, sql, val):
        with connection.cursor() as cursor:
            cursor.execute(sql, val)
            return cursor.rowcount

    def selectrecords(self, sql, val):
        with connection.cursor() as cursor:
            cursor.execute(sql, val)
            return cursor.fetchall()

    def executenonquery(self, sql, val):
        try:
            with connection.cursor() as cursor:
                cursor.execute(sql, val)
            return True
        except:
            return False

    def dispose(self):
        pass

    def __del__(self):
        pass