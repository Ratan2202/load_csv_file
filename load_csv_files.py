import pandas as pd
from sqlalchemy import create_engine, URL
import os
from dotenv import load_dotenv

load_dotenv()

# Database credentials
url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

db = create_engine(url)
conn = db.connect()

files = ['artist','canvas_size','image_link','museum','museum_hours','product_size','subject','work']

for file in files:
    file_path =rf'D:\Projects\Famous Painting\{file}.csv'
    df = pd.read_csv(file_path)
    df.to_sql(file,con=conn, if_exists='replace', index='false')
    print(f'{file} loaded successfully')

db.dispose()