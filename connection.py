import os
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

DATABASE_URL = os.getenv('DATABASE_URL')
db_engine = create_async_engine(DATABASE_URL,echo=True)
