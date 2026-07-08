from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
 
from app.database import get_db
from app.modelos import models, schemas
from app.auth.security import hash_password, verify_password, create_access_token
from app.auth.auth_utils import get_current_active_user
 
router = APIRouter(prefix="/auth", tags=["Autenticación"])


@router.post("/register", response_model=schemas.UserOut, status_code=status.HTTP_201_CREATED)
def register(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    
    if db.query(models.User).filter(models.User.email == user_in.email).first():
        raise HTTPException(status_code=400, detail="El email ya está registrado")
 

    if db.query(models.User).filter(models.User.username == user_in.username).first():
        raise HTTPException(status_code=400, detail="El username ya está en uso")
 
    nuevo_usuario = models.User(
        email=user_in.email,
        username=user_in.username,
        hashed_password=hash_password(user_in.password),
    )
 
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
 
    return nuevo_usuario
 
 
@router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
 
    usuario = db.query(models.User).filter(models.User.email == form_data.username).first()
 
    if not usuario or not verify_password(form_data.password, usuario.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
 
    if not usuario.is_active:
        raise HTTPException(status_code=400, detail="Usuario inactivo")
 
    access_token = create_access_token(data={"sub": str(usuario.id)})
 
    return schemas.Token(access_token=access_token)
 
 
@router.get("/me", response_model=schemas.UserOut)
def leer_usuario_actual(current_user: models.User = Depends(get_current_active_user)):
    return current_user