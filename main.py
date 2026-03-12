from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello():
    return {"message": "hello world!"}

@app.get('/about')
def about():
    return {'joy': 'he is a student who started learning fastapi'}