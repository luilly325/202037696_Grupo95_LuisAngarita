# Tarea 3 - Lenguajes Interpretados
# Escenario 1: Sensor BME680
# Consulta segura de registros de memoria

# Diccionario anidado del sensor
mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Nombres de los registros
nombres = {
    "0x60": "Configuracion de filtro",
    "0x61": "Control de gas",
    "0x62": "Datos de humedad"
}

# Permite consultar por nombre
alias = {
    "filtro": "0x60",
    "gas": "0x61",
    "humedad": "0x62"
}

# Control numerico de consultas
max_consultas = 5

print("SISTEMA DE CONSULTA - SENSOR BME680")
print("Registros disponibles: 0x60, 0x61, 0x62")
print("Tambien puede escribir: filtro, gas, humedad")
print("------------------------------------")

for intento in range(1, max_consultas + 1):

    print(f"\nConsulta {intento} de {max_consultas}")

    consulta = input(
        "Ingrese direccion o nombre del registro: "
    ).strip().lower()

    if consulta == "salir":
        print("Consulta finalizada.")
        break

    # Identificar la direccion
    direccion = alias.get(consulta, consulta)

    # Acceso seguro al diccionario
    registro = mapa_bme680.get(direccion)

    if registro is not None:
        print("\nRegistro encontrado")
        print("Direccion:", direccion)
        print("Nombre:", nombres.get(direccion))
        print("Estado:", registro.get("status"))
        print("Calibracion:", registro.get("calib_val"))
        print("Limite:", registro.get("limit"))
    else:
        print("Error: el registro no existe.")

print("\nFin del programa.")
