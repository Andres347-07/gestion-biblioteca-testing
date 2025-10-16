from typing import List
from .libro import Libro

class Usuario:
    def __init__(self, id_usuario: str, nombre: str):
        self.id = id_usuario
        self.nombre = nombre
        self.libros_prestados: List[Libro] = []
    
    def __str__(self):
        return f"Usuario: {self.nombre} (ID: {self.id})"
    
    def __eq__(self, other):
        if not isinstance(other, Usuario):
            return False
        return self.id == other.id
    
    def agregar_libro_prestado(self, libro: Libro):
        if libro in self.libros_prestados:
            raise ValueError(f"El usuario ya tiene prestado el libro '{libro.titulo}'")
        self.libros_prestados.append(libro)
    
    def remover_libro_prestado(self, libro: Libro):
        if libro not in self.libros_prestados:
            raise ValueError(f"El usuario no tiene prestado el libro '{libro.titulo}'")
        self.libros_prestados.remove(libro)
    
    def tiene_libro_prestado(self, libro: Libro) -> bool:
        return libro in self.libros_prestados