#pip install "fastapi[standard]"
#uv run fastapi dev
#uv run python -m fastapi dev

from fastapi import FastAPI

app = FastAPI()

# Creating server / route / endpoints
@app.get("/")
def hello_world():
    return {"Hello": "World"}   # always return in json - in web communication will be in JSON

