# Tarea 4 - Lenguajes Interpretados
# Escenario 3: Monitoreo de presión hidráulica

# Código original normalizado bajo PEP 8
historico_presion_bar = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000


def verificar_cambios_histeresis(lectura_actual):
    global historico_presion_bar

    copia_memoria = historico_presion_bar.copy()
    copia_memoria.append(lectura_actual)

    if lectura_actual > 5.0:
        print("Presion alta")
        historico_presion_bar = copia_memoria
    else:
        print("Presion estable")
        historico_presion_bar = copia_memoria


# Código optimizado
historico_presion_optimizado = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000


def verificar_presion_optimizada(lectura_actual, historial):
    """Registra la presión y verifica el límite permitido."""
    historial.append(lectura_actual)

    if lectura_actual > 5.0:
        print("Presion alta")
    else:
        print("Presion estable")


# Pruebas de funcionamiento
print("Prueba del código original:")
verificar_cambios_histeresis(5.6)

print("\nPrueba del código optimizado:")
verificar_presion_optimizada(5.6, historico_presion_optimizado)
verificar_presion_optimizada(4.5, historico_presion_optimizado)

print("\nTotal de registros:", len(historico_presion_optimizado))
