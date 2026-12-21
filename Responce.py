#THIS is show the responce model is worked like this;
from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
class User(BaseModel):
  name:str
  age:int
  password:str
class UserModel(BaseModel):
  name:str
  age:int
@app.get("/user",response_model=UserModel)
def get_data():
  return {
    'name':'subham',
    'age':21,
    'password':'12345'
          }
  #return {"error":"this is not defined"}
  #run this using uvicorn Responce:app --reload
  #this is used for client side to show the relevant data that is required for the client.
  
