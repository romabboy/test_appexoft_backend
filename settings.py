from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GOOGLE_SHEET_URL: str = 'https://docs.google.com/spreadsheets/d/1guE4DI4wQpBXPlXRKXVEeb3nH84Phq6YqgYK9M4NUT0/edit?gid=0#gid=0'
    SHEET_ID: str = '1guE4DI4wQpBXPlXRKXVEeb3nH84Phq6YqgYK9M4NUT0'

settings = Settings()