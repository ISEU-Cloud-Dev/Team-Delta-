from auth.database import Base

from .usuario import Usuario
from .tablero import Tablero
from .columna import Columna
from .tarea import Tarea

__all__ = ["Usuario", "Tablero", "Columna", "Tarea"]

# Garantizar que los modelos queden registrados sobre la metadata compartida.
def initialize_models():
    return Base.metadata
