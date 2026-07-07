from datetime import datetime
from pydantic import BaseModel, EmailStr, ConfigDict, field_validator
 
 
class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str
 
    @field_validator("username")
    @classmethod
    def username_valido(cls, v: str) -> str:
        if len(v) < 3:
            raise ValueError("El username debe tener al menos 3 caracteres")
        return v
 
    @field_validator("password")
    @classmethod
    def password_valida(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("La contraseña debe tener al menos 8 caracteres")
        return v
 
 
class UserLogin(BaseModel):
    email: EmailStr
    password: str
 
 
class UserOut(BaseModel):
    id: int
    email: EmailStr
    username: str
    is_active: bool
    created_at: datetime
 
    model_config = ConfigDict(from_attributes=True)
 
 
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
 
 
class TokenData(BaseModel):
    user_id: int | None = None