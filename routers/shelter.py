from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models.shelter as models
import schemas.shelter as schemas
from auth.jwt_handler import get_current_user

router = APIRouter(prefix="/shelters", tags=["Shelters"])

@router.post("/", response_model=schemas.Shelter, status_code=status.HTTP_201_CREATED)
def create_shelter(
    shelter: schemas.ShelterCreate, 
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    db_shelter = models.Shelter(**shelter.model_dump())
    db.add(db_shelter)
    db.commit()
    db.refresh(db_shelter)
    return db_shelter

@router.get("/", response_model=list[schemas.Shelter])
def read_shelters(db: Session = Depends(get_db)):
    return db.query(models.Shelter).all()

@router.get("/{shelter_id}", response_model=schemas.Shelter)
def read_shelter(shelter_id: int, db: Session = Depends(get_db)):
    db_shelter = db.query(models.Shelter).filter(models.Shelter.id == shelter_id).first()
    if db_shelter is None:
        raise HTTPException(status_code=404, detail="Shelter tidak ditemukan")
    return db_shelter

@router.put("/{shelter_id}", response_model=schemas.Shelter)
def update_shelter(
    shelter_id: int, 
    shelter: schemas.ShelterUpdate, 
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    db_shelter = db.query(models.Shelter).filter(models.Shelter.id == shelter_id).first()
    if db_shelter is None:
        raise HTTPException(status_code=404, detail="Shelter tidak ditemukan")
    
    update_data = shelter.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_shelter, key, value)
    
    db.commit()
    db.refresh(db_shelter)
    return db_shelter

@router.delete("/{shelter_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_shelter(
    shelter_id: int, 
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    db_shelter = db.query(models.Shelter).filter(models.Shelter.id == shelter_id).first()
    if db_shelter is None:
        raise HTTPException(status_code=404, detail="Shelter tidak ditemukan")
    
    db.delete(db_shelter)
    db.commit()
    return None
