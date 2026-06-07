from sqlalchemy import Column, Integer, String, TIMESTAMP
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Usuario(Base):
    __tablename__ = "Usuarios"

    id_usuario = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(60), nullable=False)
    correo = Column(String(40), nullable=False, unique=True)
    contrasena = Column(String(30), nullable=False)
    fecha_registro = Column(TIMESTAMP, server_default=func.now())

  
    progreso = relationship("ProgresoEstudio", back_populates="usuario")
    documentos_subidos = relationship("Documento", back_populates="subido_por_usuario")