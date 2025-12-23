import oracledb 

def get_connection():

   conn = oracledb.connect(
        user="APP_SHIVAM",
        password="shivam123",
        dsn="localhost:1521/ORCLPDB"
    )
   return conn

if __name__ == '__main__':
   conn=get_connection()
   print('Connected to ORCALE DB succesfully browww')
   conn.close()