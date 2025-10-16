import pytest
from src.prestamo import Prestamo
from src.libro import Libro
from src.usuario import Usuario

class TestPrestamo:
    def test_creacion_prestamo(self):
        libro = Libro("123", "Test", "Autor")
        usuario = Usuario("U001", "Juan")
        prestamo = Prestamo("P001", libro, usuario)
        assert prestamo.activo == True

    def test_finalizar_prestamo(self):
        libro = Libro("123", "Test", "Autor")
        usuario = Usuario("U001", "Juan")
        prestamo = Prestamo("P001", libro, usuario)
        prestamo.finalizar()
        assert prestamo.activo == False

    def test_prestamo_str(self):
        libro = Libro("123", "El Quijote", "Cervantes")
        usuario = Usuario("U001", "Juan")
        prestamo = Prestamo("P001", libro, usuario)
        assert "El Quijote" in str(prestamo)

    def test_dias_retraso_sin_retraso(self):
        libro = Libro("123", "Test", "Autor")
        usuario = Usuario("U001", "Juan")
        prestamo = Prestamo("P001", libro, usuario)
        assert prestamo.dias_retraso() == 0

    def test_finalizar_prestamo_ya_finalizado(self):
        libro = Libro("123", "Test", "Autor")
        usuario = Usuario("U001", "Juan")
        prestamo = Prestamo("P001", libro, usuario)
        prestamo.finalizar()
        with pytest.raises(ValueError):
            prestamo.finalizar()