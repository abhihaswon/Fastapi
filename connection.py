import os
from sqlalchemy import create_engine,text

DATABASE_URL = os.getenv('DATABASE_URL')
db_engine = create_engine(DATABASE_URL)
