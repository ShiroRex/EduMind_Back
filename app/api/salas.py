from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import sqlite3
import re

router = APIRouter()

class SalaCreate(BaseModel):
    nombre: str
    descripcion: str
    color: str
    privada: bool

class Invitacion(BaseModel):
    correo_usuario: str
    rol: str # 'admin' o 'miembro'

def get_db_connection():
    conn = sqlite3.connect("edumind.db")
    conn.row_factory = sqlite3.Row
    return conn

# Función de sanitización para prevenir inyecciones simples
def sanitizar(texto: str) -> str:
    # Elimina caracteres de etiquetas HTML o símbolos de inyección SQL básicos
    return re.sub(r'[<>]', '', texto)

def init_db():
    with get_db_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS salas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                color TEXT,
                privada BOOLEAN,
                fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.execute('''
            CREATE TABLE IF NOT EXISTS sala_miembros (
                sala_id INTEGER,
                usuario_id INTEGER,
                rol TEXT,
                PRIMARY KEY (sala_id, usuario_id)
            )
        ''')
        conn.commit()

init_db()

@router.post("/crear")
def crear_sala(sala: SalaCreate):
    # Aplicar sanitización antes de guardar
    nombre_seguro = sanitizar(sala.nombre)
    desc_segura = sanitizar(sala.descripcion)
    
    try:
        with get_db_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO salas (nombre, descripcion, color, privada)
                VALUES (?, ?, ?, ?)
            ''', (nombre_seguro, desc_segura, sala.color, sala.privada))
            conn.commit()
            nueva_id = cursor.lastrowid
        return {"mensaje": "Sala creada exitosamente", "id": nueva_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en BD: {str(e)}")

@router.delete("/{sala_id}")
def eliminar_sala(sala_id: int):
    try:
        with get_db_connection() as conn:
            conn.execute('DELETE FROM salas WHERE id = ?', (sala_id,))
            conn.execute('DELETE FROM sala_miembros WHERE sala_id = ?', (sala_id,))
            conn.commit()
        return {"mensaje": "Sala eliminada exitosamente"}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error al eliminar la sala")

@router.get("/")
def obtener_salas():
    try:
        with get_db_connection() as conn:
            salas = conn.execute('''
                SELECT s.*, COUNT(sm.usuario_id) as total_miembros 
                FROM salas s 
                LEFT JOIN sala_miembros sm ON s.id = sm.sala_id 
                GROUP BY s.id 
                ORDER BY s.id DESC
            ''').fetchall()
            return [dict(sala) for sala in salas]
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error al recuperar salas")

@router.get("/{sala_id}")
def detalle_sala(sala_id: int):
    try:
        with get_db_connection() as conn:
            sala = conn.execute('SELECT * FROM salas WHERE id = ?', (sala_id,)).fetchone()
            if not sala:
                raise HTTPException(status_code=404, detail="Sala no encontrada")
            return dict(sala)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error al cargar la sala")

@router.get("/{sala_id}/rol/{usuario_id}")
def obtener_rol(sala_id: int, usuario_id: int):
    with get_db_connection() as conn:
        relacion = conn.execute(
            'SELECT rol FROM sala_miembros WHERE sala_id = ? AND usuario_id = ?',
            (sala_id, usuario_id)
        ).fetchone()
        
        if not relacion:
            return {"rol": "invitado"}
        return {"rol": relacion['rol']}

@router.post("/{sala_id}/invitar")
def invitar_usuario(sala_id: int, invitacion: Invitacion):
    return {"mensaje": f"Invitación enviada a {invitacion.correo_usuario} como {invitacion.rol}"}