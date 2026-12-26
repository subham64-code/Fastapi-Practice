from fastapi import FastAPI,Status
from sqlalchemy import create_engine,Integer,String,Column
from sqlalchemy.orm import sessionmaker,Session,Declarative_Base

app=FastAPI()

DATABASE_URL="sqlite///./test.db"

Base=Declarative_Base()
SessionLocal=sessionmakr(bind=engine)
engine=create_engine(DATABASE_URL,connect_args={'check_same_thread':False})

class todo(Base):
  __tablename__:"todos"
  id=Column(Integer,primary_key:True,index=True)
  title=Column(String)
  completed=Column(String)
Base.metadata.create_all(bind=engine)
def get_db():
  db=SessionLocal()
  try:
    yield db
  finally:
    db.close()

@app.get("/")
def home(db:Session=Depends(get_db)):
  return{
            "message":"db conneected successfully"
        }
#pip install sqlalchemy

#create the api like post a new data to the test.db file in the databse ..etc

@app.post("/todos")
def create_user(title:str,db:Session=Depends(get_db)):
  t=todo(title:str,complted:False)
  db.add(t)
  db.commit()
  db.refresh(t)
  return{status=201,"message":"data created successfully","data":t}
