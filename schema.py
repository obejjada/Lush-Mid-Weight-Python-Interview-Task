import strawberry
from strawberry.schema.config import StrawberryConfig
from models import Tasks
from typing import List, Optional
from database import session_local
from datetime import datetime


@strawberry.type
class TaskType:

    id: int
    title: str
    completed: bool
    created_at: datetime
    updated_at: datetime


@strawberry.type
class Query:
    @strawberry.field
    def tasks(search: Optional[str] = None) -> List[TaskType]:
        ''' Query that returns all the tasks in the database if the search
            parameter is not given. Returns all the tasks in the database that
            contain the search parameter in the title.'''
        db = session_local()
        try:
            if search:
                search_tasks = db.query(Tasks).filter(
                    Tasks.title.contains(search)).all()
                return [TaskType(id=task.id,
                                 title=task.title,
                                 completed=task.completed,
                                 created_at=task.created_at,
                                 updated_at=task.updated_at)
                        for task in search_tasks]

            tasks = db.query(Tasks).all()
            return [TaskType(id=task.id,
                             title=task.title,
                             completed=task.completed,
                             created_at=task.created_at,
                             updated_at=task.updated_at)
                    for task in tasks]
        finally:
            db.close()

    @strawberry.field
    def task(id: int) -> Optional[TaskType]:
        ''' Query that returns the task that matches the parameter id.
            Returns Null if the id given does not exist in the database'''
        db = session_local()
        try:
            task = db.query(Tasks).filter(Tasks.id == id).first()
            if task:
                return TaskType(id=task.id,
                                title=task.title,
                                completed=task.completed,
                                created_at=task.created_at,
                                updated_at=task.updated_at)
            else:
                return None
        finally:
            db.close()

    @strawberry.field
    def incomplete_tasks() -> Optional[List[TaskType]]:
        ''' Bonus Query - Query that returns all the incomplete tasks in the
            database. Returns Null if there are no incomplete tasks'''
        db = session_local()
        try:
            incomplete = db.query(Tasks).filter(
                Tasks.completed == 0).all()
            if incomplete:
                return [TaskType(id=task.id,
                                 title=task.title,
                                 completed=task.completed,
                                 created_at=task.created_at,
                                 updated_at=task.updated_at)
                        for task in incomplete]
            else:
                return None
        finally:
            db.close()


@strawberry.type
class Mutation:
    @strawberry.mutation
    def add_task(title: str) -> TaskType:
        ''' Mutation adds a task to the database with the title parameter'''
        db = session_local()
        try:
            new_task = Tasks(title=title)
            db.add(new_task)
            db.commit()
            db.refresh(new_task)
            return TaskType(id=new_task.id,
                            title=new_task.title,
                            completed=new_task.completed,
                            created_at=new_task.created_at,
                            updated_at=new_task.updated_at)
        finally:
            db.close()

    @strawberry.mutation
    def toggle_task(id: int) -> Optional[TaskType]:
        ''' Mutations toggles the completed value of a task.
            Returns Null if the task id does not exist in the database'''
        db = session_local()
        try:
            update_task = db.query(Tasks).filter(Tasks.id == id).first()

            if update_task:
                if update_task.completed:
                    update_task.completed = False
                else:
                    update_task.completed = True
                db.commit()
                db.refresh(update_task)
                return TaskType(id=update_task.id,
                                title=update_task.title,
                                completed=update_task.completed,
                                created_at=update_task.created_at,
                                updated_at=update_task.updated_at)
            else:
                return None
        finally:
            db.close()

    @strawberry.mutation
    def delete_task(id: int) -> Optional[TaskType]:
        ''' Mutation deletes the given task id parameter from the database.
            Returns Null if the task id does not exist in the database'''
        db = session_local()
        deleted_task = db.query(Tasks).filter(Tasks.id == id).first()

        if deleted_task:
            db.delete(deleted_task)
            db.commit()
            return TaskType(id=deleted_task.id,
                            title=deleted_task.title,
                            completed=deleted_task.completed,
                            created_at=deleted_task.created_at,
                            updated_at=deleted_task.updated_at)
        else:
            return None


schema = strawberry.Schema(query=Query,
                           mutation=Mutation,
                           config=StrawberryConfig(auto_camel_case=False))
