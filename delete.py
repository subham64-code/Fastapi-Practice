from fastapi import FastAPI,HTTPException
app=FastAPI()
@app.delete("/todos/{todo_id}")
def delete_data_by_id(todo_id:int,db:Session=Depends(get_db)):
  t=db.query(todo).filter(todo.id==todo_id).first()
  if not t:
    raise HTTPException(status_code=404,details="user not found on this id")
  db.delete(t)
  db.commit()
  return {"message":"data deleted succesfully"}
  
