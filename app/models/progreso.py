from sqlalchemy import Column, Integer, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class ProgresoEstudio(Base):
    __tablename__ = "Progreso_Estudio"

    id_progreso = Column(Integer, primary_key=True, autoincrement=True)
    id_usuario = Column(Integer, ForeignKey("Usuarios.id_usuario"))
    rachas_dias = Column(Integer, default=0)
    ultima_conexion = Column(Date, nullable=False)
    examenes_hechos = Column(Integer, default=0)

    
    usuario = relationship("Usuario", back_populates="progreso")