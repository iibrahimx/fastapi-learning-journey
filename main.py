from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def index():
    return {"message": "hello world!"}


@app.get("/about")
async def about():
    return "Learning a new framework."
