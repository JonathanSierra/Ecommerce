from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from .db import SessionLocal, init_db
from . import crud, schemas

# Initialize DB (creates tables) when server starts
init_db()

app = FastAPI(title="Ecommerce Backend (dev)")

# Allow requests from the frontend dev server. For production, restrict origins.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def read_root():
    return {"status": "ok"}


@app.post("/productos/", response_model=schemas.Producto)
def create_producto(producto: schemas.ProductoCreate, db=Depends(get_db)):
    return crud.create_producto(db, producto)


@app.get("/productos/")
def list_productos(skip: int = 0, limit: int = 100, db=Depends(get_db)):
    return crud.get_productos(db, skip=skip, limit=limit)

@app.post("/productos/", response_model=schemas.Producto)
def create_producto(producto: schemas.ProductoCreate, db=Depends(get_db)):
    return crud.create_producto(db, producto)

@app.get("/productos/", response_model=list[schemas.Producto])
def list_productos(skip: int = 0, limit: int = 100, db=Depends(get_db)):
    return crud.get_productos(db, skip=skip, limit=limit)

@app.post("/usuarios/", response_model=schemas.Usuario)
def create_usuario(usuario: schemas.UsuarioCreate, db=Depends(get_db)):
    return crud.create_usuario(db, usuario)

@app.get("/usuarios/", response_model=list[schemas.Usuario])
def list_usuarios(skip: int = 0, limit: int = 100, db=Depends(get_db)):
    return crud.get_usuarios(db, skip=skip, limit=limit)
