import os
from sqlalchemy import create_engine
from sqlalchemy.orm.session import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

DEFAULT_POSTGRES_URL = (
"postgresql://neybd_user:eePTjiNK0wxlDlzYx7HAGXWtNbHcK56T@dpg-dcdddul9el5s73egcub0-a/neybd"
)

databaseUrl = os.getenv("DATABASE_URL", DEFAULT_POSTGRES_URL)

if databaseUrl.startswith("postgres://"):
    databaseUrl = databaseUrl.replace("postgres://", "postgresql://", 1)

if databaseUrl.startswith("sqlite"):
    engine = create_engine(databaseUrl, connect_args={"check_same_thread": False}, echo=True)
else:
    engine = create_engine(databaseUrl)

Session = sessionmaker(bind=engine)

Base = declarative_base()