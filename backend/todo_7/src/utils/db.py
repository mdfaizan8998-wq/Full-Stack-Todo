from sqlmodel import SQLModel, create_engine
from sqlmodel import Session
from Backend.src.utils.setting import settings

from Backend.src.users.models import Users
from Backend.src.tasks.models import Tasks



engine1 = create_engine(settings.DATABASE_URL,connect_args={"check_same_thread": False})

engine2 = create_engine(settings.DATABASE_URL_2, connect_args = {"check_same_thread": False})


def create_db():
    SQLModel.metadata.create_all(engine1)
    
def create_udb():
    SQLModel.metadata.create_all(engine2)



def get_db():
   with Session(engine1) as session:
        yield session


def get_udb():
   with Session (engine2) as session: 
         yield session

    
    


