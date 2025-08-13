from pydantic import BaseModel
from uuid import UUID

class RegisterInput(BaseModel):
    username :str 
    password : str 
    
class Token(BaseModel):
    access_token:str
    token_type:str
    
class NoteCreate(BaseModel):
    title:str
    content:str

class Note(NoteCreate):
    id: UUID
