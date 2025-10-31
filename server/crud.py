from sqlalchemy.orm import Session
from . import models, schemas


def get_productos(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Producto).offset(skip).limit(limit).all()


def create_producto(db: Session, producto: schemas.ProductoCreate):
    db_producto = models.Producto(nombre=producto.nombre, descripcion=producto.descripcion, valor=producto.valor)
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto


def get_usuarios(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Usuario).offset(skip).limit(limit).all()


def create_usuario(db: Session, usuario: schemas.UsuarioCreate):
    db_usuario = models.Usuario(cedula=usuario.cedula, nombre=usuario.nombre, apellido=usuario.apellido)
    db.add(db_usuario)
    db.commit()
    db.refresh(db_usuario)
    return db_usuario
