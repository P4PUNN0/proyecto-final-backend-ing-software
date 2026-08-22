from pydantic import BaseModel, EmailStr
from datetime import datetime

#Esquema para cuando alguien CREA un usuario
class UsiarioCrear(BaseModel):
    nombre: str
    apellido: str 
    email : EmailStr
    password: str

#Esquema parac cuando la APi responde a los datos del usuraio sin devolver el password
class UsuarioRespuesta(BaseModel):
    id: int
    nombre: str
    apellido: str 
    email : EmailStr
    fecha_creacion: datetime

    class Config:
        from_attributes = True