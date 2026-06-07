from sqlalchemy import Column, Integer, String, TIMESTAMP, ForeignKey, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class UsuarioSala(Base):
    __tablename__ = "Usuarios_Salas"
    
    id_usuario = Column(Integer, ForeignKey("Usuarios.id_usuario"), primary_key=True)
    id_sala = Column(Integer, ForeignKey("Salas_Estudio.id_sala"), primary_key=True)
    rol = Column(String(20)) 

class SalaEstudio(Base):
    __tablename__ = "Salas_Estudio"

    id_sala = Column(Integer, primary_key=True, autoincrement=True)
    nombre_sala = Column(String(30), nullable=False)
    codigo_invitacion = Column(String(20), nullable=False, unique=True)
    historial_chat = Column(Text)
    fecha_creacion = Column(TIMESTAMP, server_default=func.now())

    # Relaciones
    documentos = relationship("Documento", back_populates="sala")