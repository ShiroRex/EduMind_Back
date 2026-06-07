from sqlalchemy.orm import Session
from app.models.usuario import Usuario

class UsuarioRepository:
    def get_by_email(self, db: Session, correo: str):
        return db.query(Usuario).filter(Usuario.correo == correo).first()