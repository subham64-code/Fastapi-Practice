from fastapi import FastAPI
from sqlalchemy import create_engine,String,Integer,Column
from sqlalchemy.orm import sessionmaker,Session,Declarative_Base
DATABASE_URL="sqlite///./test.db"
app=FastAPI()
engine=create_engine(DATABASE_URL,connected_args={'check_same_thread'=False})
SessionLocal=sessionmaker(bind=engine)
Base=Declarative_Base()
class Todo(Base):
  __tablename__=="todos"
  id=Column(Integer,primary_key=True,index=True)
  text=Column(String)
  completed=Column(String)
Base.metadata.create_all(bind=engine)
def get_db():
  db=SessionLocal()
  try:
    yield db
  finally:
    db.close()
  @app.get("/")
  def home(db:Session=Depends(get_db):
    return {"message":"db connected"}
