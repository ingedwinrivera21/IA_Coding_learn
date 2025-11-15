
import unittest
from serpientes_y_escaleras import tirar_dado, crear_tablero

class TestSerpientesYEscaleras(unittest.TestCase):

    def test_tirar_dado(self):
        """Prueba que el dado devuelve un número entre 1 y 6."""
        for _ in range(100):
            lanzamiento = tirar_dado()
            self.assertIn(lanzamiento, range(1, 7))

    def test_crear_tablero(self):
        """Prueba que el tablero se crea correctamente."""
        tablero, tamano = crear_tablero()
        self.assertIsInstance(tablero, dict)
        self.assertEqual(tamano, 100)
        # Probar una escalera y una serpiente
        self.assertEqual(tablero[4], 14)
        self.assertEqual(tablero[17], 7)

if __name__ == '__main__':
    unittest.main()
