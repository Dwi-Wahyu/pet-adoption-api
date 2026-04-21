from pydantic import BaseModel, ConfigDict
from typing import Optional

class PetBase(BaseModel):
    name: str
    species: str
    age: Optional[int] = None
    shelter_id: int

class PetCreate(PetBase):
    pass

class PetUpdate(BaseModel):
    name: Optional[str] = None
    species: Optional[str] = None
    age: Optional[int] = None
    shelter_id: Optional[int] = None

class Pet(PetBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
