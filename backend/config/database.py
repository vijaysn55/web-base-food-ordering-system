import mysql.connector
from mysql.connector import Error
from config.config import Config

def get_db_connection():
    """
    Create a MySQL database connection
    Returns: MySQL connection object
    """
    try:
        connection = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE,
            port=Config.MYSQL_PORT
        )
        
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None

def execute_query(query, params=None, fetch=False):
    """
    Execute a database query
    Args:
        query: SQL query string
        params: Query parameters (tuple)
        fetch: Boolean to indicate if data should be fetched
    Returns: Query result or None
    """
    connection = get_db_connection()
    
    if not connection:
        return None
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        if fetch:
            result = cursor.fetchall()
        else:
            connection.commit()
            result = cursor.rowcount
        
        cursor.close()
        return result
    except Error as e:
        print(f"Error executing query: {e}")
        return None
    finally:
        if connection.is_connected():
            connection.close()

def execute_single_query(query, params=None):
    """
    Execute a query and fetch a single row
    """
    connection = get_db_connection()
    
    if not connection:
        return None
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        result = cursor.fetchone()
        cursor.close()
        return result
    except Error as e:
        print(f"Error executing query: {e}")
        return None
    finally:
        if connection.is_connected():
            connection.close()
