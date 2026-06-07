from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.repositories.usuario_repository import UsuarioRepository
from app.schemas.usuario import UsuarioCreate, UsuarioResponse

router = APIRouter()
repo = UsuarioRepository()

@router.post("/login")
def login(datos: UsuarioCreate, db: Session = Depends(get_db)):
    usuario = repo.get_by_email(db, datos.correo)
    if not usuario or usuario.contrasena != datos.contrasena:
        raise HTTPException(status_code=400, detail="Credenciales incorrectas")
    return {"mensaje": "Login exitoso", "id": usuario.id_usuario}

@router.post("/registro", response_model=UsuarioResponse)
def registrar(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    return repo.crear_usuario(db, usuario)