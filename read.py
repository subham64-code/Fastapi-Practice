#import HTTPException
@app.get("/todos")
def get_all_data(db:Session=Depends(get_db)):
  t=db.query(todo).all()
  return {'total':len(t),"data":t}
#for getting perticular data by id.
@app.get("/todos/{todo_id}")
def get_data_by_id(db:Session=Depends(get_db),todo_id=int):
  t=db.query(todo).filter(todo.id==todo_id).first()
  if not t:
    raise HTTPException({status_code=404,'title':'data not found'}
  return t
  
