import pytest
from src.biblioteca import Biblioteca
from src.libro import Libro
from src.usuario import Usuario

class TestBiblioteca:
    def setup_method(self):
        self.biblioteca = Biblioteca()
        self.libro = Libro("123", "Cien años", "Garcia")
        self.usuario = Usuario("U001", "Juan")

    def test_agregar_libro(self):
        self.biblioteca.agregar_libro(self.libro)
        assert self.libro.isbn in self.biblioteca.catalogo

    def test_registrar_usuario(self):
        self.biblioteca.registrar_usuario(self.usuario)
        assert self.usuario.id in self.biblioteca.usuarios

    def test_prestar_libro(self):
        self.biblioteca.agregar_libro(self.libro)
        self.biblioteca.registrar_usuario(self.usuario)
        prestamo = self.biblioteca.prestar_libro("123", "U001")
        assert prestamo.activo == True

    def test_buscar_libros(self):
        self.biblioteca.agregar_libro(self.libro)
        resultados = self.biblioteca.buscar_libros("titulo", "Cien")
        assert len(resultados) == 1

    def test_prestamo_libro_no_existente(self):
        self.biblioteca.registrar_usuario(self.usuario)
        with pytest.raises(ValueError):
            self.biblioteca.prestar_libro("999", "U001")