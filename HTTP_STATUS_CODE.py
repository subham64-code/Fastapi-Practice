#here i make the code for the statuscode and custome response,error handelling 
from fastapi import FastAPI,status,HTTPException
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
@app.get("/user_data",response_model=UseR)
def get_all_data():
  return {'message':status,'data':l,'success':'200 ok'}
@app.get("/user_data/{name}",response_model=UseR,status_code=status.HTTP_200_OK)
def get_name_by_data(name:str):
  for i in l:
    if i.name==name:
      return {"message":"200-ok","data":i,"extra":{"message":"all are true","dj":"subham"}}
  return {"error":"name is not found in the list"}
@app.put("/user_data/{name}",status_code=status.HTTP_201_CREATED)
def update_data(user:User,name:str=None):
  if name==None:
    raise HTTPException(status_code=400,detail="this name is not exist")
  else:
    l[name]=user
    return {'data':l,'message':'updated successfully'}
print('Thank You')
  
