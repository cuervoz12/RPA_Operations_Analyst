
import unittest
from resumen_turno import ( contar_niveles, primer_error, enmascarar_pacientes, analizar_duraciones, analizar_memoria)

print("=== PRUEBAS AUTOMATICAS ===")
class TestResumenTurno(unittest.TestCase):

    # Prueba 1: contar niveles
    def test_contar_niveles(self):
        lineas = [
            "2026-10-17 01:00:00 UTC INFO Inicio",
            "2026-10-17 01:01:00 UTC DEBUG Procesando",
            "2026-10-17 01:02:00 UTC WARN Advertencia",
            "2026-10-17 01:03:00 UTC ERROR Fallo",
            "2026-10-17 01:04:00 UTC ERROR Fallo",
            "2026-10-17 01:05:00 UTC FATAL Detenido"
        ]

        resultado = contar_niveles(lineas)
        esperado = {"DEBUG": 1, "INFO": 1, "WARN": 1, "ERROR": 2, "FATAL": 1}
        self.assertEqual(resultado, esperado)

    # Prueba 2: primer error y zona horaria
    def test_primer_error(self):
        lineas = [ "2026-10-17 02:00:00 UTC INFO Inicio", "2026-10-17 02:31:14 UTC ERROR Fallo", "2026-10-17 03:00:00 UTC ERROR Otro fallo"]
        utc, colombia = primer_error(lineas)
        self.assertEqual(utc.isoformat(), "2026-10-17T02:31:14+00:00")
        self.assertEqual(colombia.isoformat(), "2026-10-16T21:31:14-05:00")

    # Prueba 3: protección de datos sensibles
    def test_enmascaramiento(self):
        lineas = ['2026-10-17 02:09:31 UTC DEBUG ' 'paciente_id=999123456 ' 'nombre="Persona Ficticia" ' 'dx=DIAGNOSTICO123']

        resultado = enmascarar_pacientes(lineas)
        salida = "\n".join(resultado)
        # Verificar que no se expongan datos sensibles
        self.assertNotIn("999123456", salida)
        self.assertNotIn("Persona Ficticia", salida)
        self.assertNotIn("DIAGNOSTICO123", salida)
        # Verificar que realmente se enmascaró la línea
        self.assertEqual(len(resultado), 1)
        self.assertIn("paciente_id=***", salida)
        self.assertIn("nombre=***", salida)
        self.assertIn("dx=***", salida)

    # Prueba 4: aumento de duración
    def test_analizar_duraciones(self):
        filas = []

        for dia, duracion in enumerate([20, 20, 20, 40], start=1):
            filas.append({"bot": "bot_prueba", "fecha": f"2026-10-{dia:02d}", "ejecuciones_esperadas": "1",  "duracion_promedio_min": str(duracion) })

        resultado = analizar_duraciones(filas)
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0]["bot"], "bot_prueba")
        self.assertEqual(resultado[0]["aumento"], 100.0)

    # Prueba 5: aumento de memoria
    def test_analizar_memoria(self):
        lineas = [
            "2026-10-17 02:00:00 UTC WARN Uso de memoria: 89%",
            "2026-10-17 02:10:00 UTC WARN Uso de memoria: 90%",
            "2026-10-17 02:15:00 UTC WARN Uso de memoria: 94%",
            "2026-10-17 02:20:00 UTC WARN Uso de memoria: 95%",
            "2026-10-17 02:30:00 UTC WARN Uso de memoria: 99%",
        ]

        resultado = analizar_memoria(lineas)
        self.assertEqual(len(resultado), 4)
        estados = [alerta["estado"] for alerta in resultado]
        self.assertEqual(estados, [ "ADVERTENCIA", "ADVERTENCIA", "CRITICO", "CRITICO"])
        self.assertEqual(resultado[-1]["memoria"], 99.0)

if __name__ == "__main__":
    unittest.main()
