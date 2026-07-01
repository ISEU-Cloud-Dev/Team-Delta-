from fastapi import APIRouter

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.get("/")
def root():
    return {"message": "Hello WORLD!"}