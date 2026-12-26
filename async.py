import time
import asyncio
import fastapi from FastAPI
#here we use asyncio for async input and output operations and then it is process all the data without using the non blocking state.
async def get_data():
  await asyncio.sleep(3) #loading for 3 seconds
  return {'message":"thank you"}
