from fastapi import FastAPI
from database import engine, Base
import models.shelter, models.pet, models.user
from routers import shelter, pet, auth

# Membuat tabel di database secara otomatis
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Pet Adoption API",
    description="API untuk manajemen adopsi hewan di berbagai shelter",
    version="1.0.0"
)

app.include_router(auth.router, prefix="/auth")
app.include_router(shelter.router)
app.include_router(pet.router) 

@app.get("/")
def root():
    return {"message": "Selamat datang di Pet Adoption API. Akses /docs untuk dokumentasi."}
