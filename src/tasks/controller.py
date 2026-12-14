from src.tasks.schema import taskSchema,taskUpdateSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException,status
def create_task(body:taskSchema,db:Session):
    print(body.model_dump)
    new_task = TaskModel(
        title=body.title,
        description=body.description,
        priority=body.priority,
        status=body.status
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {
        "message":"new task has been created successfully...",
        "data":new_task
    }

def get_tasks(db:Session):
    return db.query(TaskModel).all()

def update_task(body:taskUpdateSchema,db:Session):
    existing_task=db.query(TaskModel).filter(TaskModel.id==body.id).first()

    if not existing_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Task not found...")

    existing_task.title=body.title
    existing_task.description=body.description
    existing_task.priority=body.priority
    existing_task.status=body.status

    db.commit()
    db.refresh(existing_task)

    return {
        "message":"updated successfully...",
        "data":existing_task
    }

def delete_task(id:str,db:Session):
    existing_task=db.query(TaskModel).filter(TaskModel.id==id).first()
   
    if not existing_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Task not found...")

    db.delete(existing_task)
    db.commit()

    return {
        "message":"task has been deleted successfully..."
    }
