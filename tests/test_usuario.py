import pytest
from src.usuario import Usuario
from src.libro import Libro

class TestUsuario:
    def test_creacion_usuario(self):
        usuario = Usuario("U001", "Juan")
        assert usuario.id == "U001"
        assert usuario.libros_prestados == []

    def test_agregar_libro_prestado(self):
        usuario = Usuario("U001", "Juan")
        libro = Libro("123", "Test", "Autor")
        usuario.agregar_libro_prestado(libro)
        assert libro in usuario.libros_prestados

    def test_remover_libro_prestado(self):
        usuario = Usuario("U001", "Juan")
        libro = Libro("123", "Test", "Autor")
        usuario.agregar_libro_prestado(libro)
        usuario.remover_libro_prestado(libro)
        assert libro not in usuario.libros_prestados

    def test_tiene_libro_prestado(self):
        usuario = Usuario("U001", "Juan")
        libro = Libro("123", "Test", "Autor")
        usuario.agregar_libro_prestado(libro)
        assert usuario.tiene_libro_prestado(libro) == True

    def test_usuario_str(self):
        usuario = Usuario("U001", "Maria")
        assert "Maria" in str(usuario)