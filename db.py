from mysql.connector.pooling import MySQLConnectionPool
from dotenv import load_dotenv
import os
# Loads database credentials from .env file instead of hardcoding them here.
# os.getenv() retrieves the stored values as environment variables.
# This keeps sensitive credentials separate from source code and GitHub.
load_dotenv()

pool= MySQLConnectionPool(
    pool_name='freelancer_desk_pool',
    pool_size=1,
    pool_reset_session=False,
    autocommit=False,
     host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    user=os.getenv("DB_USER"),
    passwd=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME"),
    ssl_ca=os.getenv("DB_SSL_CA")

)

def get_connection():
    return pool.get_connection()



