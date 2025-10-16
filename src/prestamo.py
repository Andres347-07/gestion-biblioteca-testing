from datetime import datetime, timedelta
from .libro import Libro
from .usuario import Usuario

class Prestamo:
    def __init__(self, id_prestamo: str, libro: Libro, usuario: Usuario):
        self.id = id_prestamo
        self.libro = libro
        self.usuario = usuario
        self.fecha_prestamo = datetime.now()
        self.fecha_devolucion = None
        self.activo = True
    
    def __str__(self):
        estado = "Activo" if self.activo else "Devuelto"
        return f"Préstamo {self.id}: {self.libro.titulo} -> {self.usuario.nombre} ({estado})"
    
    def __eq__(self, other):
        if not isinstance(other, Prestamo):
            return False
        return self.id == other.id
    
    def finalizar(self):
        if not self.activo:
            raise ValueError("El préstamo ya está finalizado")
        self.activo = False
        self.fecha_devolucion = datetime.now()
    
    def dias_retraso(self) -> int:
        if self.activo:
            dias_transcurridos = (datetime.now() - self.fecha_prestamo).days
            return max(0, dias_transcurridos - 15)  # 15 días de plazo
        return 0