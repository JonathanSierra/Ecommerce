from pydantic import BaseModel
from typing import Optional


class ProductoBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    valor: int


class ProductoCreate(ProductoBase):
    pass


class Producto(ProductoBase):
    id: int

    class Config:
        orm_mode = True


class UsuarioBase(BaseModel):
    cedula: int
    nombre: str
    apellido: str


class UsuarioCreate(UsuarioBase):
    pass


class Usuario(UsuarioBase):
    id: int

    class Config:
        orm_mode = True
