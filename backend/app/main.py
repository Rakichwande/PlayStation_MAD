
from fastapi import FastAPI
app = FastAPI(title = "PlayStation Studio Backend")
@app.get("/")
def root ():
    return {"message": "Backend running successfully"}
