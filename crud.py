from sqlalchemy.orm import Session
from . import models, schemas


def get_note(db: Session, note_id: int):
    return db.query(models.Note).filter(models.Note.id == note_id).first()

#Получаем все записи таблицы
def get_notes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Note).offset(skip).limit(limit).all()


def create_note(db: Session, data: schemas.NoteCreate):
    note = models.Note(**data.model_dump())
    db.add(note)
    db.commit()
    db.refresh(note)
    return note


def update_note(db: Session, note_id: int, data: schemas.NoteUpdate):
    note = get_note(db, note_id)
    if not note:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(note, field, value)
    db.commit()
    db.refresh(note)
    return note


def delete_note(db: Session, note_id: int):
    note = get_note(db, note_id)
    if not note:
        return False
    db.delete(note)
    db.commit()
    return True