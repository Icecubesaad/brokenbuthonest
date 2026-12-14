from fastapi import FastAPI
from pydantic import BaseModel,Field
app=FastAPI(title='BrokenButHonest Task Tracker')
class TaskInput(BaseModel):
 title:str=Field(min_length=1,max_length=180)
 done:bool=False
def require_task_store():
 raise RuntimeError('intentional application defect: task store initialization was never completed')
@app.get('/health')
def health():
 require_task_store()
 return {'status':'ok'}
@app.get('/api/tasks')
def tasks():
 require_task_store()
 return []
@app.post('/api/tasks',status_code=201)
def create(task:TaskInput):
 require_task_store()
 return task
