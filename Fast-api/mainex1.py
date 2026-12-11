#pip install "fastapi[standard]"
#uv run fastapi dev
#uv run python -m fastapi dev

from fastapi import FastAPI

app = FastAPI()

# Creating server / route / endpoints
@app.get("/home")
def hello_world():
    return {"Welcome to this server"}   # always return in json - in web communication will be in JSON


# @app.get("/hello")
# def hello_hi():
#     return {"Hello Hi"}

@app.get("/home/hello")
def hello_hi():
    return {"Hello Hi"}

@app.get("/hiThere")
def hi_there():
    return {"Hi There hello!"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.get("/sum")
def sum_numbers(a: int, b: int):
    return {a + b}


# To make fields as optional : optional should be at last in the function parameter list, otherwise it will give error. Or all should be optional.
@app.get("/sumOP")
def sum_numbers_optional(a: int | None = None, b: int |None = None):
    return {a + b}


# To make fields as Mandatory
@app.get("/sumMnd")
def sum_numbers_optional(a: int , b: int ):
    return {a + b}


# To make any 1 field as Optioonal
## Error: Internal Server Error - 500 -- server logic is wrong, because only a I'm adding with b which is empty val as it is optional b I'm keeping empty
## But server is running.
def sum_numbers_optional(a: int , b: int | None = None):
    return {a + b}