from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
origins=["http://localhost:3000/",'..',..etc]
app=FastAPI()

app.add_middleware(CORSMiddleware,allow_origins=origins,allow_headers=['*'],allow_methods=['*'],allow_credentials=True)
@app.get('/'):
def home():
  return{'message':'cors available'}
