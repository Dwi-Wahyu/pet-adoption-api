from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import models.pet as models_pet
import models.shelter as models_shelter
import schemas.pet as schemas_pet
from auth.jwt_handler import get_current_user

router = APIRouter(prefix="/pets", tags=["Pets"])

@router.post("/", response_model=schemas_pet.Pet, status_code=status.HTTP_201_CREATED)
def create_pet(
    pet: schemas_pet.PetCreate, 
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user) 
):
    # Validasi: Pastikan Shelter tujuan ada di database
    shelter = db.query(models_shelter.Shelter).filter(models_shelter.Shelter.id == pet.shelter_id).first()
    if not shelter:
        raise HTTPException(status_code=404, detail="Shelter ID tidak ditemukan")
    
    db_pet = models_pet.Pet(**pet.model_dump())
    db.add(db_pet)
    db.commit()
    db.refresh(db_pet)
    return db_pet

@router.get("/", response_model=list[schemas_pet.Pet])
def read_pets(db: Session = Depends(get_db)):
    return db.query(models_pet.Pet).all()

@router.get("/{pet_id}", response_model=schemas_pet.Pet)
def read_pet(pet_id: int, db: Session = Depends(get_db)):
    db_pet = db.query(models_pet.Pet).filter(models_pet.Pet.id == pet_id).first()
    if not db_pet:
        raise HTTPException(status_code=404, detail="Pet tidak ditemukan")
    return db_pet

@router.put("/{pet_id}", response_model=schemas_pet.Pet)
def update_pet(
    pet_id: int, 
    pet: schemas_pet.PetUpdate, 
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    db_pet = db.query(models_pet.Pet).filter(models_pet.Pet.id == pet_id).first()
    if not db_pet:
        raise HTTPException(status_code=404, detail="Pet tidak ditemukan")
    
    if pet.shelter_id:
        shelter = db.query(models_shelter.Shelter).filter(models_shelter.Shelter.id == pet.shelter_id).first()
        if not shelter:
            raise HTTPException(status_code=404, detail="Shelter ID tidak ditemukan")

    update_data = pet.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_pet, key, value)
    
    db.commit()
    db.refresh(db_pet)
    return db_pet

@router.delete("/{pet_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pet(
    pet_id: int, 
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    db_pet = db.query(models_pet.Pet).filter(models_pet.Pet.id == pet_id).first()
    if not db_pet:
        raise HTTPException(status_code=404, detail="Pet tidak ditemukan")
    db.delete(db_pet)
    db.commit()
    return None
