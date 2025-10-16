from typing import List, Optional, Dict
from .libro import Libro
from .usuario import Usuario
from .prestamo import Prestamo

class Biblioteca:
    def __init__(self):
        self.catalogo: Dict[str, Libro] = {}
        self.usuarios: Dict[str, Usuario] = {}
        self.prestamos: Dict[str, Prestamo] = {}
        self._contador_prestamos = 0
    
    def agregar_libro(self, libro: Libro):
        if libro.isbn in self.catalogo:
            raise ValueError(f"El libro con ISBN {libro.isbn} ya existe en el catálogo")
        self.catalogo[libro.isbn] = libro
    
    def eliminar_libro(self, isbn: str):
        if isbn not in self.catalogo:
            raise ValueError(f"Libro con ISBN {isbn} no encontrado")
        libro = self.catalogo[isbn]
        if not libro.disponible:
            raise ValueError("No se puede eliminar un libro que está prestado")
        del self.catalogo[isbn]
    
    def registrar_usuario(self, usuario: Usuario):
        if usuario.id in self.usuarios:
            raise ValueError(f"Usuario con ID {usuario.id} ya está registrado")
        self.usuarios[usuario.id] = usuario
    
    def dar_baja_usuario(self, id_usuario: str):
        if id_usuario not in self.usuarios:
            raise ValueError(f"Usuario con ID {id_usuario} no encontrado")
        usuario = self.usuarios[id_usuario]
        if usuario.libros_prestados:
            raise ValueError("No se puede dar de baja a un usuario con libros prestados")
        del self.usuarios[id_usuario]
    
    def prestar_libro(self, isbn: str, id_usuario: str) -> Prestamo:
        if isbn not in self.catalogo:
            raise ValueError(f"Libro con ISBN {isbn} no encontrado")
        
        if id_usuario not in self.usuarios:
            raise ValueError(f"Usuario con ID {id_usuario} no encontrado")
        
        libro = self.catalogo[isbn]
        usuario = self.usuarios[id_usuario]
        
        if not libro.disponible:
            raise ValueError(f"El libro '{libro.titulo}' no está disponible")
        
        # Realizar el préstamo
        libro.prestar()
        usuario.agregar_libro_prestado(libro)
        
        self._contador_prestamos += 1
        prestamo = Prestamo(f"P{self._contador_prestamos:04d}", libro, usuario)
        self.prestamos[prestamo.id] = prestamo
        
        return prestamo
    
    def devolver_libro(self, id_prestamo: str):
        if id_prestamo not in self.prestamos:
            raise ValueError(f"Préstamo con ID {id_prestamo} no encontrado")
        
        prestamo = self.prestamos[id_prestamo]
        
        if not prestamo.activo:
            raise ValueError("El préstamo ya está finalizado")
        
        # Realizar la devolución
        prestamo.finalizar()
        prestamo.libro.devolver()
        prestamo.usuario.remover_libro_prestado(prestamo.libro)
    
    def buscar_libros(self, criterio: str, valor: str) -> List[Libro]:
        criterio = criterio.lower()
        valor = valor.lower()
        
        if criterio == "titulo":
            return [libro for libro in self.catalogo.values() 
                   if valor in libro.titulo.lower()]
        elif criterio == "autor":
            return [libro for libro in self.catalogo.values() 
                   if valor in libro.autor.lower()]
        elif criterio == "isbn":
            return [libro for libro in self.catalogo.values() 
                   if valor in libro.isbn.lower()]
        else:
            raise ValueError(f"Criterio de búsqueda no válido: {criterio}")
    
    def obtener_libros_disponibles(self) -> List[Libro]:
        return [libro for libro in self.catalogo.values() if libro.disponible]
    
    def obtener_libros_prestados(self) -> List[Libro]:
        return [libro for libro in self.catalogo.values() if not libro.disponible]
    
    def obtener_prestamos_activos(self) -> List[Prestamo]:
        return [prestamo for prestamo in self.prestamos.values() if prestamo.activo]