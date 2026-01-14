from fastapi import FastAPI
from app.api import router

app = FastAPI(title="Life Design Dashboard API")

# Include the routes we defined in api.py
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    # Run the server on port 8000
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)