from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models

#Create tables
models.Base.metadata.create_all(bind=engine)

#Get session for data base
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class Celular(BaseModel):
    id: str
    marca: str
    precio: float

    class Config:
        orm_mode = True

class Cliente(BaseModel):
    id: str
    nombre: str
    telefono: str

    class Config:
        orm_mode = True

class Proveedor(BaseModel):
    id: str
    nombre: str
    telefono: str

    class Config:
        orm_mode = True

celulares=[
    Celular(id="1", marca="Samsung", precio=1200),
    Celular(id="2", marca="Iphone", precio=2500)
]

clientes=[
    Cliente(id="1", nombre="Carlos", telefono="3214111019"),
    Cliente(id="2", nombre="Manuel", telefono="3124104754")
]

proveedores=[
    Proveedor(id="1", nombre="Tecnimobile", telefono="3187776655"),
    Proveedor(id="2", nombre="Alumcel", telefono="3147761232")
]

#Create app FastAPI
app = FastAPI()
templates = Jinja2Templates(directory="templates")
#Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

#Get celulares list
@app.get("/celulares", response_model=List[Celular])
def get_celulares(db: Session = Depends(get_db)):
    try:
        data = db.query(models.CelularDB).all()
        print("Celulares encontrados:", data)
        return data
    except Exception as e:
        print("ERROR: ", e)
        raise HTTPException(status_code=500, detail=str(e))
    
#Create new cellphone
@app.post("/celulares", status_code=201)
def create_celular(celular: Celular, db: Session = Depends(get_db)):
    db_celular = models.CelularDB(**celular.dict())
    db.add(db_celular)
    db.commit()
    db.refresh(db_celular)
    return {"message": "New cellphone created"}

#Delete a cellphone by ID
@app.delete("/celulares/{id}")
def delete_celular(id:str, db: Session = Depends(get_db)):
    celular = db.query(models.CelularDB).filter(models.CelularDB.id == id).first()
    if not celular:
        raise HTTPException(status_code=404, detail="The cellphone was not found")
    db.delete(celular)
    db.commit()
    return {"message": f"The cellphone with the id {id} has been deleted"}

#Update a cellphone by ID
@app.put("/celulares/{id}")
def update_celular(id:str, celular: Celular, db: Session = Depends(get_db)):
    celular_db = db.query(models.CelularDB).filter(models.CelularDB.id == id).first()
    if not celular_db:
        raise HTTPException(status_code=404, detail="The Cellphone was not found")
    celular_db.marca = celular.marca
    celular_db.precio = celular.precio
    db.commit()
    return {"message": "Cellphone updated"}

#Get clients list
@app.get("/clientes", response_model=List[Cliente])
def get_clientes(db: Session = Depends(get_db)):
    try:
        data = db.query(models.ClienteDB).all()
        print("Clientes encontrados:", data)
        return data
    except Exception as e:
        print("ERROR: ", e)
        raise HTTPException(status_code=500, detail=str(e))
    
#Create new client
@app.post("/clientes", status_code=201)
def create_clientes(cliente: Cliente, db: Session = Depends(get_db)):
    db_cliente = models.ClienteDB(**cliente.dict())
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return {"message": "New client created"}

#Delete a client by ID
@app.delete("/clientes/{id}")
def delete_cliente(id:str, db: Session = Depends(get_db)):
    cliente = db.query(models.ClienteDB).filter(models.ClienteDB.id == id).first()
    if not cliente:
        raise HTTPException(status_code=404, detail="The client was not found")
    db.delete(cliente)
    db.commit()
    return {"message": f"The client with the id {id} has been deleted"}

#Update a cellphone by ID
@app.put("/clientes/{id}")
def update_cliente(id:str, cliente: Cliente, db: Session = Depends(get_db)):
    cliente_db = db.query(models.ClienteDB).filter(models.ClienteDB.id == id).first()
    if not cliente_db:
        raise HTTPException(status_code=404, detail="The Client was not found")
    cliente_db.nombre = cliente.nombre
    cliente_db.telefono = cliente.telefono
    db.commit()
    return {"message": "Client updated"}

#Get suppliers list
@app.get("/proveedores", response_model=List[Proveedor])
def get_proveedores(db: Session = Depends(get_db)):
    try:
        data = db.query(models.ProveedorDB).all()
        print("Proveedores encontrados:", data)
        return data
    except Exception as e:
        print("ERROR: ", e)
        raise HTTPException(status_code=500, detail=str(e))
    
#Create new client
@app.post("/proveedores", status_code=201)
def create_proveedores(proveedor: Proveedor, db: Session = Depends(get_db)):
    db_proveedor = models.ProveedorDB(**proveedor.dict())
    db.add(db_proveedor)
    db.commit()
    db.refresh(db_proveedor)
    return {"message": "New supplier created"}

#Delete a client by ID
@app.delete("/proveedores/{id}")
def delete_proveedor(id:str, db: Session = Depends(get_db)):
    proveedor = db.query(models.ProveedorDB).filter(models.ProveedorDB.id == id).first()
    if not proveedor:
        raise HTTPException(status_code=404, detail="The supplier was not found")
    db.delete(proveedor)
    db.commit()
    return {"message": f"The supplier with the id {id} has been deleted"}

#Update a cellphone by ID
@app.put("/proveedores/{id}")
def update_proveedor(id:str, proveedor: Proveedor, db: Session = Depends(get_db)):
    proveedor_db = db.query(models.ProveedorDB).filter(models.ProveedorDB.id == id).first()
    if not proveedor_db:
        raise HTTPException(status_code=404, detail="The Supplier was not found")
    proveedor_db.nombre = proveedor.nombre
    proveedor_db.telefono = proveedor.telefono
    db.commit()
    return {"message": "Supplier updated"}