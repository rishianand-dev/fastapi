from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello Bunny"}
@app.get("/api")
def read_root():
    return {"message": "Hello Bunny api"}