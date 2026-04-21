from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from .pet import Pet

class ShelterBase(BaseModel):
    name: str
    location: str

class ShelterCreate(ShelterBase):
    pass

class ShelterUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None

class Shelter(ShelterBase):
    id: int
    pets: List[Pet] = []

    model_config = ConfigDict(from_attributes=True)
