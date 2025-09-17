from fastapi import FastAPI
from routes import google_sheet

app = FastAPI()
app.include_router(google_sheet.router)