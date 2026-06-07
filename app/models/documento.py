from sqlalchemy import Column, Integer, String, TIMESTAMP, ForeignKey, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Documento(Base):
    __tablename__ = "Documentos"

    id_documento = Column(Integer, primary_key=True, autoincrement=True)
    nombre_archivo = Column(String(255), nullable=False)
    id_sala = Column(Integer, ForeignKey("Salas_Estudio.id_sala"))
    subido_por = Column(Integer, ForeignKey("Usuarios.id_usuario"))
    fecha_subida = Column(TIMESTAMP, server_default=func.now())

    
    sala = relationship("SalaEstudio", back_populates="documentos")
    subido_por_usuario = relationship("Usuario", back_populates="documentos_subidos")
    materiales = relationship("MaterialGenerado", back_populates="documento")

class MaterialGenerado(Base):
    __tablename__ = "Material_Generado"

    id_material = Column(Integer, primary_key=True, autoincrement=True)
    id_documento = Column(Integer, ForeignKey("Documentos.id_documento"))
    tipo = Column(String(20))
    contenido_json = Column(Text, nullable=False)

    
    documento = relationship("Documento", back_populates="materiales")