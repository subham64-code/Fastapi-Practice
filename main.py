#Here i wrote the complete structure of the fastapi api creation and display this things.
from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
todos=[]
#here the todos is an list for storing the temporary values.and uvicorn is the temp server and basemodel with pydantic are used for the schema validation purpose.
class Todo(BaseModel):
  id:int
  name:str
  work:str
  notify:bool
#create api
@app.post("/todos")
def create_api(todo:Todo,notify:bool=False):
  todos.append(todo)
  return {'message':"todo added successfully"}
#read api
@app.get("/todos")
def see_all_data():
  return todos
@app.get("/todos/{t_id}")
def get_data_by_id(t_id:int):
  for t in todos:
    if t.id==t_id:
      return t
  return {"error":"todo not found"}
#update api
@app.put("/todos/{t_id}")
def update_by_id(t_id:int,u:Todo):
  for index,t in enumerate(todos):
    if t.id==t_id:
      todos[index]=u
      return {"message":"update successfully",'data':todos,'updated data':todos[index]}
  return {'error':'todos not found/invalid id is givem'}

#update api(dynamically)
@app.put("/todos/{t_id}")
def update_by_id(t_id:int=0,u:Todo,notify:notify):
    if t_id<=len(todos):
      todos[t_id]=Todo
      return {"message":"update successfully",'data':todos,'updated data':todos[t_id],'notify':notify}
  return {'error':'todos not found/invalid id is givem'}



#delete api
@app.delete("/todos/{t_id}")
def delete_by_id(t_id:int):
  for index,t in enumerate(todos):
    if t.id==t_id:
      k=todos.pop(index)
      return {"message":"update successfully",'data':todos,'deleted data':k}
  return {'error':'todos not found/invalid id is givem'}
print('thank you')

#run this using uvicorn main:app --reload where in side the venv-virtual environment

