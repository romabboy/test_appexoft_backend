from fastapi import FastAPI
from routes import google_sheet, waterflow

app = FastAPI()
app.include_router(google_sheet.router)
app.include_router(waterflow.router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)