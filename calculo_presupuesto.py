"""
Nombre del Programa: Calculadora de Presupuesto para Proyecto Electrónico
Autor: Kevin Ramos
Descripción: Este programa calcula el costo total de una cantidad de componentes,
aplica el IVA y determina si el costo está dentro del presupuesto disponible.
"""

def calcular_presupuesto():
    # --- Declaración de Variables (Identificadores en snake_case) ---

    # 1. Tipo de dato STRING (Cadena de texto)
    nombre_proyecto = "Fuente de Poder 12V"

    # 2. Tipo de dato INTEGER (Entero)
    cantidad_componentes = 8

    # 3. Tipo de dato FLOAT (Decimal)
    precio_unitario = 4.50  # Precio por componente en dólares
    presupuesto_disponible = 40.00
    tasa_iva = 0.15  # 15% de IVA

    # --- Lógica del Programa ---

    # Calculamos el subtotal (multiplicación simple)
    subtotal = cantidad_componentes * precio_unitario

    # Calculamos el valor del IVA
    valor_iva = subtotal * tasa_iva

    # Calculamos el costo total sumando el IVA
    costo_total = subtotal + valor_iva

    # 4. Tipo de dato BOOLEAN (Verdadero/Falso)
    # Verificamos si el presupuesto alcanza (True si alcanza, False si no)
    es_viable = presupuesto_disponible >= costo_total

    # --- Salida de Datos (Imprimir en consola) ---
    print("--- REPORTE DE PROYECTO ---")
    print(f"Proyecto: {nombre_proyecto}")
    print(f"Cantidad de piezas: {cantidad_componentes}")
    print(f"Costo Total (con IVA): ${costo_total:.2f}")
    print(f"Presupuesto disponible: ${presupuesto_disponible:.2f}")
    print("-" * 30)
    print(f"¿Es viable el proyecto?: {es_viable}")

# Ejecutar la función principal
if __name__ == '__main__':
    calcular_presupuesto()