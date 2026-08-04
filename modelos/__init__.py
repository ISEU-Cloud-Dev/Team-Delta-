from auth.database import Base

from .usuario import Usuario
from .tablero import Tablero
from .columna import Columna
from .tarea import Tarea
from .notificacion import Notificacion

__all__ = ["Usuario", "Tablero", "Columna", "Tarea", "Notificacion"]

# Garantizar que los modelos queden registrados sobre la metadata compartida.
def initialize_models():
    return Base.metadata
