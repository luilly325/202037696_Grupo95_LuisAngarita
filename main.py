"""Sistema integrado de automatización industrial."""

from pathlib import Path
import runpy


RUTA_BASE = Path(__file__).resolve().parent


def menu_principal():
    """Permite seleccionar los módulos del sistema."""

    while True:
        print("\n========================================")
        print(" SISTEMA DE AUTOMATIZACIÓN INDUSTRIAL")
        print(" UNAD - Lenguajes Interpretados")
        print("========================================")
        print("1. Control de caudal")
        print("2. Consulta del sensor BME680")
        print("3. Monitoreo de presión hidráulica")
        print("4. Salir")
        print("========================================")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            runpy.run_path(
                str(RUTA_BASE / "tarea_2" / "control.py"),
                run_name="__main__"
            )

        elif opcion == "2":
            runpy.run_path(
                str(RUTA_BASE / "tarea_3" / "diccionarios.py"),
                run_name="__main__"
            )

        elif opcion == "3":
            runpy.run_path(
                str(RUTA_BASE / "tarea_4" / "optimizacion.py"),
                run_name="__main__"
            )

        elif opcion == "4":
            print("Sistema finalizado correctamente.")
            break

        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
