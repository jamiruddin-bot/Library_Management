import sys

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from controller.library_controller import router
from database import Base, engine
from repository.library_database import LibraryDatabase

# Stop here if the database is not reachable (a helpful message is already printed)
database = LibraryDatabase()
if not database.check_connection():
    sys.exit(1)

# Create the "books" table if it does not exist, then add the sample books
Base.metadata.create_all(engine)
database.add_sample_books()

app = FastAPI(title="Community Library")

# Lets index.html call this API from the browser
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)
app.include_router(router)


# Send the frontend files to the browser
@app.get("/", include_in_schema=False)
def home_page():
    return FileResponse("index.html")


@app.get("/style.css", include_in_schema=False)
def style_file():
    return FileResponse("style.css")


@app.get("/script.js", include_in_schema=False)
def script_file():
    return FileResponse("script.js")


# Must stay at the very end of the file
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
