#import HTTPException with FastAPI
@app.post("/todos/{todos_id}")
def update_by_id(title:str,db:Session=Depends(get_db),todos_id:int):
  t=db.query(todo).filter(todo.id==todo_id).first())
  if not t:
    raise HTTPException(status_code=404,detail='todos not found')
  todo.title=title
  db.commit()
  db.refresh(t)
  return {"message":"db updated successfully",status_code:201,'data':t}
