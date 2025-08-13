from fastapi import APIRouter,HTTPException,Depends
from schemas import NoteCreate
from schemas import Note
from uuid import UUID
import uuid
from auth import get_current_user

router = APIRouter()

notes = []

@router.get("/notes")

def all_note(current_user : dict = Depends(get_current_user)):
    return notes

@router.post("/notes")

def create_note(note:NoteCreate , current_user: dict = Depends(get_current_user)):
    
    note_id = str(uuid.uuid4())
    new_note = Note(id=uuid.UUID(note_id), title=note.title, content=note.content)

    notes.append(new_note)
    return new_note

@router.get("/notes/{id}")

def get_note_by_id(id:UUID , current_user: dict = Depends(get_current_user)):
    for note in notes:
        if note["id"] == id:
            return note
    raise HTTPException(status_code=404, detail="Note not found")

@router.put("/notes/{id}")

def update_note(id:UUID , note:NoteCreate ,current_user: dict = Depends(get_current_user)):
    for n in notes:
        if n["id"] == id:
            n["title"] = note.title
            n["content"] = note.content
            return n
    raise HTTPException(status_code=404, detail="Note not found")

@router.delete("/notes/{id}")

def delete_note(id:UUID , current_user: dict = Depends(get_current_user)):

    for note in notes:
        if note["id"] == id:
            notes.remove(note)
            return{"message":"note deleted successfully"}
            
    raise HTTPException(status_code=404, detail="Note not found")


