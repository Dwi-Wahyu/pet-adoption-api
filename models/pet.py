from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Pet(Base):
    __tablename__ = "pets"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    species = Column(String, nullable=False)  # Contoh: Kucing, Anjing
    age = Column(Integer)
    
    # Foreign Key ke tabel shelters
    shelter_id = Column(Integer, ForeignKey("shelters.id"))

    # Relasi balik ke Shelter
    shelter = relationship("Shelter", back_populates="pets")