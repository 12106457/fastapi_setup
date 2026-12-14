from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from src.tasks import controller
from src.utils.db import Base,get_db
from src.utils.helper import verify_token
task_routes=APIRouter(prefix='/task')
from src.tasks.schema import taskSchema,taskResponseSchema,taskUpdateSchema
@task_routes.post('/')
def create_task(body:taskSchema,db:Session=Depends(get_db)):
    return controller.create_task(body,db)

@task_routes.get('/')
def get_tasks(db=Depends(get_db),user=Depends(verify_token)):
    return controller.get_tasks(db)

@task_routes.put('/')
def update_task(body:taskUpdateSchema,db=Depends(get_db)):
    return controller.update_task(body,db)

@task_routes.delete('/{id}')
def delete_task(id:str,db=Depends(get_db)):
    return controller.delete_task(id,db)

