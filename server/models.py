from sqlalchemy import Column, Integer, String
from .db import Base


class Producto(Base):
    __tablename__ = "Productos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), index=True, nullable=False)
    descripcion = Column(String(500), nullable=True)
    valor = Column(Integer, nullable=False)


class Usuario(Base):
    __tablename__ = "Usuarios"

    id = Column(Integer, primary_key=True, index=True)
    cedula = Column(Integer, nullable=False, index=True)
    nombre = Column(String(50), nullable=False)
    apellido = Column(String(50), nullable=False)
