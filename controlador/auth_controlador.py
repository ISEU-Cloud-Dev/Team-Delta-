from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from auth.database import get_db
from modelos.usuario import Usuario
from modelos.schemas.schemas import Token, UserCreate, UserOut
from auth.security import hash_password, verify_password, create_access_token
from auth.auth_utils import get_current_active_user

router = APIRouter(prefix="/auth", tags=["Autenticación"])


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(user_in: UserCreate, db: Session = Depends(get_db)):
    if db.query(Usuario).filter(Usuario.email == user_in.email).first():
        raise HTTPException(status_code=400, detail="El email ya está registrado")

    if db.query(Usuario).filter(Usuario.username == user_in.username).first():
        raise HTTPException(status_code=400, detail="El username ya está en uso")

    nuevo_usuario = Usuario(
        email=user_in.email,
        username=user_in.username,
        hashed_password=hash_password(user_in.password),
    )

    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)

    return nuevo_usuario


@router.post("/login", response_model=Token)
async def login(request: Request, db: Session = Depends(get_db)):
    content_type = request.headers.get("content-type", "")

    if "application/json" in content_type:
        payload = await request.json()
        login_value = payload.get("username") or payload.get("email")
        password = payload.get("password")
    else:
        form_data = await request.form()
        login_value = form_data.get("username") or form_data.get("email")
        password = form_data.get("password")

    if not login_value or not password:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Se requieren username/email y password",
        )

    usuario = db.query(Usuario).filter(
        (Usuario.email == login_value) | (Usuario.username == login_value)
    ).first()

    if not usuario or not verify_password(password, usuario.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if not usuario.is_active:
        raise HTTPException(status_code=400, detail="Usuario inactivo")

    access_token = create_access_token(data={"sub": str(usuario.id)})

    return {"access_token": access_token, "token_type": "bearer"}


@router.get("/me", response_model=UserOut)
def leer_usuario_actual(current_user: Usuario = Depends(get_current_active_user)):
    return current_user