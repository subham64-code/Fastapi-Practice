from fastapi import FastAPI,HTTPException,Request
app=FastAPI()
@app.middleware('http') #we also use https also.
async def middle_ware(request:Request,call_next):
  print('Request Received')
  response=await call_next(request)
  print('response sent')
  return response
