import pytest
from src.biblioteca import Biblioteca
from src.libro import Libro
from src.usuario import Usuario

class TestIntegracion:
    def setup_method(self):
        self.biblioteca = Biblioteca()
        
        # Libros de prueba
        self.libros = [
            Libro("001", "Cien años de soledad", "Gabriel García Márquez"),
            Libro("002", "El Quijote", "Miguel de Cervantes"),
            Libro("003", "1984", "George Orwell"),
            Libro("004", "Orgullo y prejuicio", "Jane Austen")
        ]
        
        # Usuarios de prueba
        self.usuarios = [
            Usuario("U001", "Ana García"),
            Usuario("U002", "Carlos López"),
            Usuario("U003", "María Rodríguez")
        ]
        
        # Agregar libros y usuarios a la biblioteca
        for libro in self.libros:
            self.biblioteca.agregar_libro(libro)
        
        for usuario in self.usuarios:
            self.biblioteca.registrar_usuario(usuario)
    
    def test_flujo_completo_prestamo_devolucion(self):
        # Préstamo exitoso
        prestamo = self.biblioteca.prestar_libro("001", "U001")
        
        # Verificar estado después del préstamo
        assert prestamo.activo == True
        assert self.libros[0] in self.usuarios[0].libros_prestados
        assert self.libros[0].disponible == False
        assert len(self.biblioteca.obtener_prestamos_activos()) == 1
        
        # Devolución exitosa
        self.biblioteca.devolver_libro(prestamo.id)
        
        # Verificar estado después de la devolución
        assert prestamo.activo == False
        assert self.libros[0] not in self.usuarios[0].libros_prestados
        assert self.libros[0].disponible == True
        assert len(self.biblioteca.obtener_prestamos_activos()) == 0
    
    def test_prestamo_libro_no_existente(self):
        with pytest.raises(ValueError, match="Libro con ISBN ISBN_INEXISTENTE no encontrado"):
            self.biblioteca.prestar_libro("ISBN_INEXISTENTE", "U001")
    
    def test_prestamo_usuario_no_existente(self):
        with pytest.raises(ValueError, match="Usuario con ID U999 no encontrado"):
            self.biblioteca.prestar_libro("001", "U999")
    
    def test_prestamo_libro_no_disponible(self):
        # Primer préstamo exitoso
        self.biblioteca.prestar_libro("001", "U001")
        
        # Intentar prestar el mismo libro a otro usuario
        with pytest.raises(ValueError, match="no está disponible"):
            self.biblioteca.prestar_libro("001", "U002")
    
    def test_devolucion_prestamo_no_existente(self):
        with pytest.raises(ValueError, match="Préstamo con ID P9999 no encontrado"):
            self.biblioteca.devolver_libro("P9999")
    
    def test_devolucion_prestamo_ya_finalizado(self):
        prestamo = self.biblioteca.prestar_libro("001", "U001")
        self.biblioteca.devolver_libro(prestamo.id)
        
        with pytest.raises(ValueError, match="El préstamo ya está finalizado"):
            self.biblioteca.devolver_libro(prestamo.id)
    
    def test_multiples_prestamos_simultaneos(self):
        # Realizar múltiples préstamos
        prestamo1 = self.biblioteca.prestar_libro("001", "U001")
        prestamo2 = self.biblioteca.prestar_libro("002", "U002")
        prestamo3 = self.biblioteca.prestar_libro("003", "U003")
        
        # Verificar estados
        assert len(self.biblioteca.obtener_prestamos_activos()) == 3
        assert len(self.biblioteca.obtener_libros_disponibles()) == 1  # Solo queda 1 disponible
        
        # Realizar devoluciones
        self.biblioteca.devolver_libro(prestamo1.id)
        self.biblioteca.devolver_libro(prestamo2.id)
        
        # Verificar estados después de devoluciones
        assert len(self.biblioteca.obtener_prestamos_activos()) == 1
        assert len(self.biblioteca.obtener_libros_disponibles()) == 3
    
    def test_busqueda_avanzada_integracion(self):
        # Realizar búsquedas con diferentes criterios
        resultados_titulo = self.biblioteca.buscar_libros("titulo", "cien")
        assert len(resultados_titulo) == 1
        assert resultados_titulo[0].titulo == "Cien años de soledad"
        
        resultados_autor = self.biblioteca.buscar_libros("autor", "cervantes")
        assert len(resultados_autor) == 1
        assert resultados_autor[0].autor == "Miguel de Cervantes"
        
        resultados_isbn = self.biblioteca.buscar_libros("isbn", "003")
        assert len(resultados_isbn) == 1
        assert resultados_isbn[0].isbn == "003"