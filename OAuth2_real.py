from fastapi import FastAPI,Depends,HTTPException
from jose import jwt,JWTError
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from passlib.context import CryptContext
from datetime import datetime,timezone,timedelta

app=FastAPI()

SECRET_KEY="mysecret"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

pwd_context=CryptContext(schemes=['bcrypt'],deprecated='auto')
oauth2_schema=OAuth2PasswordBearer(tokenUrl='login')

fake_user_db={"admin":{"username":'admin','hashed_password':pwd_context.hash('12345')}}

def hash_password(password:str):
  return pwd_context.hash(password)
def verify_password(plain_password:str,hash_password:str):
  return pwd_context.verify(plain_password,hash_password)

def create_token(data:dict):
  to_encode=data.copy()
  expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
  to_encode.update({'exp':expire})
  return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

@app.post('/login')
def login(form_data:OAuth2PasswordRequestForm=Depends()):
  user=fake_user_db.get(form_data.username)
  if not user or not verify_password(form_data.password,user['hashed_password']):
    raise HTTPException(status_code=400,detail='user not found')
  access_token=create_token({'sub':form_data.username})
  return {'access_token':access_token,'token_type':'bearer'}

def verify_token(token:str=Depends(oauth2_schema)):
  try:
    payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    username:str=payload.get('sub')
    if username is None:
      raise HTTPException(status_code=401,detail='invalid token')
    return username
  except JWTError:
    raise HTTPException(status_code=401,detail='invalid token')

@app.get('/secure')
def secure(username:str=Depends(verify_token)):
  return {'message':'you are authorized','data':username}
