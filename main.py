import sqlite3 
import pandas as p
database = 'basketball.sqlite'
c = sqlite3.connect(database)
print ("opened database successfully")
tables = p.read_sql("""select * from sqlite_master where type = 'table'""",c)
print(tables)
player = p.read_sql("""select name from pragma_table_info('Player')""",c)
print(f"the player column name is {player}")