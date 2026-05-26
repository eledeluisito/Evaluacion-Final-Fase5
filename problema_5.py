# ==========================================
# Fase 5 - Evaluación Final POA
# Problema 5: Horas trabajadas de un equipo
# ==========================================

# 1. FUNCIÓN: Calcula el total de horas y clasifica la jornada
def evaluar_jornada(horas_dias):
    # Sumamos todas las horas de la lista recibida
    total_horas = sum(horas_dias)
    
    # Estructura de control (condicional) para clasificar la jornada
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
        
    return total_horas, clasificacion

# 2. FUNCIÓN PRINCIPAL: Maneja la matriz y la repetición
def main():
    # Matriz con los datos requeridos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Gómez", 8, 8, 8, 8, 8],     # Total: 40 (Horario Estándar)
        ["Carlos Ruiz", 9, 9, 8, 9, 8],   # Total: 43 (Sobretiempo)
        ["Luis Mendoza", 8, 7, 8, 8, 7],  # Total: 38 (Horario Estándar)
        ["María Pérez", 10, 8, 9, 8, 8]   # Total: 43 (Sobretiempo)
    ]

    print("--- INFORME DE RECURSOS HUMANOS: HORAS SEMANALES ---")
    print("-" * 52)
    
    # Estructura de repetición (Ciclo FOR) para recorrer la matriz
    for recurso in matriz_horas:
        nombre = recurso[0]             # El primer elemento es el nombre
        horas_trabajadas = recurso[1:]  # Del segundo elemento en adelante son las horas
        
        # Llamamos a la función enviándole solo los números (horas)
        total, clasificacion = evaluar_jornada(horas_trabajadas)
        
        # Salida de resultados en pantalla
        print(f"Recurso: {nombre}")
        print(f"Total horas semanales: {total}")
        print(f"Clasificación: {clasificacion}")
        print("-" * 52)

# Ejecución del programa
if __name__ == "__main__":
    main()