from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker
from source_folder.utils.settings import final_setting

base=declarative_base()
engine=create_engine(url=final_setting.Db_connection,pool_pre_ping=True)
local_session=sessionmaker(bind=engine, autoflush=False,autocommit=False)

def get_db():
    session=local_session()
    try:
        yield session
    finally:
        session.close()