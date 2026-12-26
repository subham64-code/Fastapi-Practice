#for jwt access in login api
#pip install python-jose(javascript object signature and encription)
# from fastapi import FastAPI,Header,Depends,HTTPException
# from datetime import timezone,timedelta,datetime
# from jose import jwt
# app=FastAPI()
# ALGORITHM="HS256"
# SECRET_KEY="mysecret"
# # generate token
# def create_token(data:dict):
#   to_encode=data.copy()
#   expire=datetime.now(timezone.utc)+timedelta(minutes=30)
#   to_encode.update({"exp":expire})
#   token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
#   return token
# #login api for token generation
# @app.post("/login")
# def login(username:str,password:str):
#   if username!='admin' or password!="12345":
#     raise HTTPException(status_code=401,detail="unauthorized//invalid username or password")
#   token=create_token({"sub":username})
#   return {"access_token":token}
# def verify_token(token:str=Header(None)):
#   try:
#     payload=jwt.decode(token,SECRET_KEY,algorithm=[ALGORITHM])
#     return payload
#   except:
#     raise HTTPException(status_code=401,detail:'invalid or expired token')
#   @app.get("/user")
#   def secure_data(user=Depends(verify_token):
#     return {"message":"secure data accessed","user":user}


from fastapi import FastAPI,HTTPException,Header,Depends,Status
from datetime import datetime,timezone,timedelta
from jose import jwt
SECRET_KEY="mysecret"
ALGORITHM="HS256"
def create_token(data:dict):
  to_encode=data.copy()
  expire=datetime.now(timizone.utc)+timedelta(minutes=30)
  to_encode.update({'exp':expire})
  token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
  return token
@app.get("/login")
def login(userid:str,password:str):
  if userid!='admin' or password!='12345':
    raise HTTPException(status_code=404,details='invalid username or password')
  token=create_token({'sub':userid})
  return {'access token':token}
def verify_token(token:str=Header(None)):
  try:
    payload=jwt.decode(token,SECRET_KEY,alforithm=[ALGORITHM])
    return payload
  except:
    raise HTTPException(status_code=401,detail='unauthorized')
@app.get('/secure')
def secure_data(user=Depends(verify_token):
  return{'message':'data fetched successfully','data':user)
         
  
  
  
  
    
  
  

