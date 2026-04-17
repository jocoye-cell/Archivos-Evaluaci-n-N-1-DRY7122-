import requests
import unittest

# --- FUNCIÓN DE PRODUCCIÓN ---
def obtener_datos_dispositivo(device_id):
    """
    Obtiene datos de un 'dispositivo' (simulado con usuarios de JSONPlaceholder)
    """
    url = f"https://jsonplaceholder.typicode.com/users/{device_id}"
    try:
        respuesta = requests.get(url)
        # Verificamos que la petición sea exitosa
        respuesta.raise_for_status()
        return respuesta.json()
    except Exception as e:
        return None

# --- CLASE DE PRUEBAS UNITARIAS ---
class TestMonitoreoSDN(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Datos para las pruebas
        cls.device_id_prueba = 1
        cls.datos = obtener_datos_dispositivo(cls.device_id_prueba)

    # 1. Validación de Tipo de Dato
    def test_tipo_dato(self):
        """Comprobar que devuelva un diccionario (objeto JSON analizado)"""
        self.assertIsInstance(self.datos, dict, "La función debería retornar un diccionario.")

    # 2. Validación de Integridad de Atributos
    def test_integridad_atributos(self):
        """Verificar que el objeto contenga claves esenciales (id o username)"""
        self.assertIn('id', self.datos, "El objeto no contiene la clave esencial 'id'")
        self.assertIn('username', self.datos, "El objeto no contiene la clave esencial 'username'")

    # 3. Validación de Valor Esperado
    def test_valor_esperado(self):
        """Confirmar que para el ID 1, el username coincida con el registro maestro"""
        valor_maestro = "Bret"  # Valor real esperado de la API para ID 1
        self.assertEqual(self.datos['username'], valor_maestro, f"El username debería ser {valor_maestro}")

if __name__ == "__main__":
    # Ejecuta las pruebas unitarias
    unittest.main()
