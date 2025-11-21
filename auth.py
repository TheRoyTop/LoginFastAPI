# app/auth.py
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
import models, schemas
from database import get_db

router = APIRouter()

@router.post("/login", response_model=schemas.UserResponse)
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):
    """
    1️⃣ Recibe un email y contraseña desde el frontend.
    2️⃣ Busca al usuario en la base de datos (por ahora, simulada).
    3️⃣ Si existe y la contraseña coincide, devuelve sus datos.
    4️⃣ Si no, lanza un error HTTP.
    """
    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    # Si no existe el usuario
    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    # Si la contraseña no coincide
    if db_user.password != user.password:
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")

    # Si todo está bien
    return db_user
