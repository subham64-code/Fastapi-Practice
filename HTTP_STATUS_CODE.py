#here i make the code for the statuscode and custome response,error handelling 
from fastapi import FastAPI,status
from pydantic import BaseModel
app=FastAPI()
l=[]
class User(BaseModel):
  name:str
  age:int
  password:str
class UseR(BaseModel):
  name:str
  age:int
@app.post("/user_data",status_code=status.HTTP_201_CREATED)
def create(user:User):
  l.append(user)
  return {'message':'user created successfully'}
@app.get("/user_data",response_model:UseR)
def get_all_data():
  return 
