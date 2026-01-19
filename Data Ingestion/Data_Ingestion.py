import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

from urllib.parse import quote_plus
load_dotenv()

password = quote_plus(os.getenv("DB_PASSWORD"))

engine = create_engine(
    f"mysql+pymysql://{os.getenv('DB_USER')}:{password}"
    f"@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
)

df = pd.read_csv("flights_cleaned.csv")

df.to_sql(
    name="flights",
    con=engine,
    if_exists="replace",
    index=False,
    method="multi",
    chunksize=1000
)
