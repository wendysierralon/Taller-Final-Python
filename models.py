from sqlalchemy import Column, Float, String
from database import Base

class CelularDB(Base):
    __tablename__ = "celulares"

    id = Column(String, primary_key=True, index=True)
    marca = Column(String, index=True)
    precio = Column(Float)

class ClienteDB(Base):
    __tablename__ = "clientes"

    id = Column(String, primary_key=True, index=True)
    nombre = Column(String, index=True)
    telefono = Column(String)

class ProveedorDB(Base):
    __tablename__ = "proveedores"

    id = Column(String, primary_key=True, index=True)
    nombre = Column(String, index=True)
    telefono = Column(String)