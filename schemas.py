from pydantic import BaseModel,EmailStr

#Esquema para registrarse
class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str

#Esquema para Mostrar Usuarios
class UserResponse(BaseModel):
    id: int 
    full_name: str
    email: EmailStr

#Esquema para Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str
