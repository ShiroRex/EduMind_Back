from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base

from app.api.documentos import router as router_documentos
from app.api.ia import router as router_ia
from app.api.material import router as router_material
from app.api.usuarios import router as router_usuarios
from app.api.salas import router as router_salas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="EduMind API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(router_usuarios, prefix="/usuario", tags=["Usuarios"])
app.include_router(router_documentos, prefix="/documentos", tags=["Documentos"])
app.include_router(router_ia, prefix="/ia", tags=["IA"])


app.include_router(router_material, prefix="/material", tags=["Materiales"])


app.include_router(router_salas, prefix="/salas", tags=["Salas"])

@app.get("/")
def read_root():
    return {"mensaje": "Backend operativo"}