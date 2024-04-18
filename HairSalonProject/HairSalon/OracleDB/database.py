import oracledb
from db_config import *
class Database:
    
    def __init__(self, autocommit=True):
        """Initialises the connection for the database """
        self.__connection = self.__connect()
        self.__connection.autocommit = autocommit
        
    db = Database()

    if __name__ == '__main__':
        db.run_sql_script("HairSalonProject\\HairSalon\\OracleDB\\Schema.sql")
        
    def __connect(self):
        """ Connects to the database """
        return oracledb.connect(user=user, password=psw, host=host,  service_name=sn)

    def __run_file(self, file_path):
        """ Run the file given """
        statement_parts = []
        with self.__connection.cursor() as cursor:
            with open(file_path, 'r') as f:
                for line in f:
                    if line[:2] == '--':
                        continue
                    statement_parts.append(line)
                    if line.strip('\n').strip('\n\r').strip().endswith(';'):
                        statement = "".join(
                            statement_parts).strip().rstrip(';')
                        if statement:
                            try:
                                cursor.execute(statement)
                            except Exception as e:
                                print(e)
                        statement_parts = []
                        
    def close(self):
        """ Closes the connection """
        if self.__connection is not None:
            self.__connection.close()
            self.__connection = None

    def get_cursor(self):
        """ returns the cursor """
        for i in range(3):
            try:
                return self.__connection.cursor()
            except Exception as e:
                self.__reconnect()

    def __reconnect(self):
        """ reconnects """
        try:
            self.close()
        except oracledb.Error as f:
            pass
        self.__connection = self.__connect()

    def run_sql_script(self, sql_filename):
        if os.path.exists(sql_filename):
            self.__connect()
            self.__run_file(sql_filename)
            self.close()
        else:
            print('Invalid Path')

    

