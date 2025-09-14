from fastapi import FastAPI
import uvicorn
from database import base, engine
from strawberry.fastapi import GraphQLRouter
import schema


app = FastAPI()

base.metadata.create_all(bind=engine)

graphql_app = GraphQLRouter(schema.schema)
app.include_router(graphql_app, prefix="/graphql")


def main():
    # Run the FastAPI app using uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")


if __name__ == "__main__":
    main()
