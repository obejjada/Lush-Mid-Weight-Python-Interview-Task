# Task list API service

FastAPI server using GraphQL to provide an API for making CRUD operations to a local SQLite database

## Installation

1. Clone repository
1. Create a virtual environment `python -m venv venv`
1. Activate virtual environment `venv/Scripts/activate`
1. Install dependencies using requirements.txt `pip install -r ./requirements.txt`

## Run server
1. Start uvicorn server `python main.py`
1. In the browser, navigate to the address - 127.0.0.1:8000/graphql


# Queries

### Tasks

Query returns all tasks in the database. Optional parameter `search` returns tasks that contain the term in the title.

<pre>
query{
  tasks(search: Optional[str] -> None) {
    id
    title
    completed
    created_at
    updated_at
  }
}
</pre>

### Task by id
Query returns task that match the `id` parameter given. Returns Null if the task id does not exist in the database.

<pre>
query{
  task(id:int) {
    id
    title
    completed
    created_at
    updated_at
  }
}
</pre>

### Incomplete Tasks
Bonus Query - Query returns all the tasks in the database that are not completed (value in the `completed` column is False). Returns Null if there are no incomplete tasks in the database.

<pre>
query{
  incomplete_tasks {
    id
    title
    completed
    created_at
    updated_at
  }
}
</pre>

# Mutations

### Create task
Mutation creates a task with the `title` parameter. Returns the task created.

<pre>
mutation{
  add_task(title: str) {
    id
    title
    completed
    created_at
    updated_at
  }
}
</pre>

### Toggle task
Mutation updates the `completed` field in the database. If the value was True, it is changed to False. If the value was False, it is changed to True. Returns Null if the task id does not exist in the database.

<pre>
mutation{
  toggle_task(id:int) {
    id
    title
    completed
    created_at
    updated_at
  }
}
</pre>

### Delete Task
Mutation deletes the task with the given `id` from the database. Returns Null if the task id does not exist in the database.

<pre>
mutation{
  delete_task(id:int) {
    id
    title
    completed
    created_at
    updated_at
  }
}
</pre>


# Error handling discussion

For complex error scenarios, creating custom error type will allow the code to return detail information about the error. Returning custom error types will allow the front end developers to better handle the error by displaying helpful messages to the user or re-directing the user to a different place.