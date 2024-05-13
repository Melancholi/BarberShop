import os
import oracledb 
from HairSalon.OracleDB.db_config import user, psw, host,sn

class Database:
    def __init__(self):
        # self.__connection = oracledb.connect(user=user, password=psw,host=host,service_name=sn)
        # self.__connection.autocommit = True
        pass
    def __connect(self):
        return oracledb.connect(user=user, password=psw,host=host,service_name=sn)
    
    # def  db_conn (self): 
    #     return self.__connection

    def __run_file(self, file_path):
        statement_parts = []
        with self.__connect().cursor() as cursor:
            # pdb.set_trace()
            with open(file_path, 'r') as f:
                for line in f:
                    if line[:2]=='--': continue
                    statement_parts.append(line)
                    if line.strip('\n').strip('\n\r').strip().endswith(';'):
                        statement = "".join( statement_parts).strip().rstrip(';')
                        if statement:
                            try:
                                # pdb.set_trace()
                                cursor.execute(statement)
                            except Exception as e:
                                print(e)
                        statement_parts = []

    # def close(self):
    #     '''Closes the connection'''
    #     if self.__connection is not None:
    #         self.__connection.close()
    #         self.__connection = None

    # def get_cursor(self):
    #         for i in range(3):
    #             try:
    #                 return self.__connection.cursor()
    #             except Exception as e:
    #                 # Might need to reconnect
    #                 self.__reconnect()

    # def __reconnect(self):
    #     try:
    #         self.close()
    #     except oracledb.Error as f:
    #         pass
    #     self.__connection = self.__connect()

    

    def run_sql_script(self, sql_filename):
        if os.path.exists(sql_filename):
            self.__connect()
            self.__run_file(sql_filename)
            self.close()
        else:
            print('Invalid Path')
# ----------------------------------

    def get_all_from_table (self, table):
        '''Returns all records from a provided table'''
        try:
            # with self.db_conn():
            with self.__connect() as conn:
                with conn.cursor() as cursor:
                    qry=f"SELECT * FROM {table}"
                    cursor.execute(qry)
                    results = cursor.fetchall()
                return results   
        except oracledb.Error as err:
            print(err)


    def get_specific_from_table (self, table, condition):
        '''Returns records which match a condition from the provided table'''
        try:
            # with self.db_conn():
            with self.__connect() as conn:
                with conn.cursor() as cursor:
                    qry=f"SELECT * FROM {table} WHERE {condition}"
                    cursor.execute(qry)
                    results = cursor.fetchall()
                return results   
        except oracledb.Error as err:
            print(err)

    def get_specific_field_from_table(self,field,table,condition):
        '''Returns fields which match a condition from the provided table'''
        try:
            # with self.db_conn():
            with self.__connect() as conn:
                with conn.cursor() as cursor:
                    qry=f"SELECT {field} FROM {table} WHERE {condition}"
                    cursor.execute(qry)
                    result = cursor.fetchone()
                return result
        except oracledb.Error as err:
            print(err)
    def sort_table (self, table, condition):
        '''Returns records from a table sorted by a specified condition'''
        try:
            # with self.db_conn():
            with self.__connect() as conn:
                with conn.cursor() as cursor:
                    qry=f"SELECT * FROM {table} ORDER BY {condition}"
                    cursor.execute(qry)
                    results = cursor.fetchall()
                return results   
        except oracledb.Error as err:
            print(err)

    def add_specific_to_table(self,table,data):
        try:
            # with self.db_conn():
            with self.__connect() as conn:
                with conn.cursor() as cursor:
                    columns = ', '.join(data.keys())
                    placeholder = ', '.join(':' + key for key in data.keys())
                    qry =f"INSERT INTO {table} ({columns}) VALUES ({placeholder})"

                    cursor.execute(qry, data)
                    conn.commit()
        except oracledb.Error as err:
            print(err)

            
    def update_specific_to_table(self, table, update_data, condition):
        try:
            # with self.db_conn():
            with self.__connect() as conn:
                with conn.cursor() as cursor:
                    columns = ', '.join([f"{key} = :{key}" for key in update_data.keys()])
                    qry = f"""UPDATE {table} SET {columns} WHERE {condition}"""
                    cursor.execute(qry, update_data)
                    conn.commit()
        except oracledb.Error as err:
            print(err)

            
    def delete_specific_from_table(self,table,condition):
        try:
            # with self.db_conn():
            with self.__connect() as conn:
                with conn.cursor() as cursor:
                    qry =f"DELETE FROM {table} WHERE {condition}"
                    cursor.execute(qry)
                    conn.commit()
        except oracledb.Error as err:
            print(err)

# ----------------------                   
# ----------------------------
#  1.	Create two global variables:
# •	an instance of Database class that you call db.
db = Database()
# 2.	Call run_sql_script on database.sql  if the script (database.py) is run in isolation.
if __name__ == '__main__':
    db.run_sql_script("database.sql")
    db.close()