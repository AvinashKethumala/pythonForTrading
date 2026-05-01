import mysql.connector

connection = mysql.connector.connect()
cursor = connection.cursor()

query = "select * from grprec;"
cursor.execute(query)
cursor.close()
connection.close()



# import pandas as pd
# import sqlalchemy
# from sqlalchemy import create_engine


