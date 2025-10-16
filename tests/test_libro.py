import pytest
from src.libro import Libro

class TestLibro:
    def test_creacion_libro(self):
        libro = Libro("123", "Test", "Autor")
        assert libro.isbn == "123"
        assert libro.disponible == True

    def test_prestar_libro_disponible(self):
        libro = Libro("123", "Test", "Autor")
        libro.prestar()
        assert libro.disponible == False

    def test_prestar_libro_no_disponible(self):
        libro = Libro("123", "Test", "Autor")
        libro.prestar()
        with pytest.raises(ValueError):
            libro.prestar()

    def test_devolver_libro(self):
        libro = Libro("123", "Test", "Autor")
        libro.prestar()
        libro.devolver()
        assert libro.disponible == True

    def test_libro_str(self):
        libro = Libro("123", "El Quijote", "Cervantes")
        assert "El Quijote" in str(libro)