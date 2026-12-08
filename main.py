from fastapi import FastAPI

app = FastAPI(title="Study Pacer API")


@app.get("/")
def read_root():
  return {"status": "Study Pacer API is running!"}
