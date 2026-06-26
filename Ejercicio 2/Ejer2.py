def main():
    """Placeholder for Ejercicio 2.

    This file was empty — added a minimal entry point so it's runnable.
    To run the interactive ticket system, execute:
        python "..\vigilant-guacamole\EjerGuia.py"
    """
    print("Ejercicio 2 placeholder. See vigilant-guacamole/EjerGuia.py for the interactive demo.")


if __name__ == "__main__":
    main()

def mostrar_menu():
    print("=====Menú Principal=====")
    print("1. Agregar ticket")
    print("2. Buscar ticket")
    print("3. Eliminar ticket")
    print("4. Actualizar estado")
    print("5. Mostrar tickets")
    print("6. Salir")
    print("========================")

def leer_opcion():
    opcion = 0

    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
            if opcion < 1 or opcion > 6:
                print("Error: la opción debe estar entre 1 y 6. ")
        except ValueError:
            print("Error: debe ingresar un número entero. ")
    return opcion

def validar_asunto(valor):
    return valor.strip() != ""

def validar_impacto(valor):
    return 1 <= valor <= 10

def validar_horas_estimadas(valor):
    return valor > 0

def agregar_ticket(tickets):
    asunto = input("Asunto del ticket: ")

    try:
        impacto = int(input("Nivel de impacto: "))
        horas_estimadas = float(input("Horas estimadas de resolución: "))
    except ValueError:
        print("Error: los datos numéricos no tienen el formato esperado.")
        return
    if not validar_asunto(asunto):
        print("Error: no puede estar vacío ni compuesto solo por espacios.")
    elif not validar_impacto(impacto):
        print("Error: Debe ser un número entero entre 1 y 10.")
    elif not validar_horas_estimadas(horas_estimadas):
        print("Error: Debe ser un número decimal mayor que cero.")
    else:
        nuevo_ticket = {
            "asunto": asunto.strip(),
            "impacto": impacto,
            "horas_estimadas": horas_estimadas,
            "escalado": False
        }
        tickets.append(nuevo_ticket)
        print("Ticket agregado correctamente.")

def buscar_ticket(tickets, dato_busqueda):
    posicion = -1
    i = 0

    while i < len(tickets) and posicion == -1:
        if tickets[i]["asunto"] == dato_busqueda:
            posicion = i
            i += 1
            return posicion

def eliminar_ticket(tickets):
    dato_busqueda = input("Ingrese el valor de asunto del ticket a eliminar: ").strip()
    posicion = buscar_ticket(tickets, dato_busqueda)
    if posicion != -1:
        tickets.pop(posicion)
        print("Ticket eliminado correctamente.")
    else:
        print(f"El registro '{dato_busqueda}' no se encuentra registrado. ")

def actualizar_estado(tickets):
    for ticket in tickets:
        if ticket["impacto"] >= 7:
            ticket["escalado"] = True
        else:
            ticket["escalado"] = False

def mostrar_tickets(tickets):
    actualizar_estado(tickets)
    print("===Lista de tickets===")

    if len(tickets) == 0:
        print("No hay registros para mostrar. ")
    else:
        for ticket in tickets:
            print(f"Asunto del ticket: {ticket['asunto']}")
            print(f"Nivel de impacto: {ticket['impacto']}")
            print(f"Horas estimadas de resolución: {ticket['horas_estimadas']}")
            if ticket["escalado"]:
                print("Estado: ESCALADO")
            else: 
                print("Estado: NORMAL")
            print("***************************************")

tickets = []
continuar = True

while continuar:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_ticket(tickets)
    elif opcion == 2:
        dato_busqueda = input("Ingrese el valor de asunto del ticket a buscar: ").strip()
        posicion = buscar_ticket(tickets, dato_busqueda)

        if posicion != -1:
            print("Registro encontrado: ")
            print(tickets[posicion])
        else:
            print("No se encontró el registro solicitado. ")
    
    elif opcion == 3:
        eliminar_ticket(tickets)
    elif opcion == 4:
        actualizar_estado(tickets)
        print("Estados actualizados correctamente. ")
    elif opcion == 5:
        mostrar_tickets(tickets)
    else:
        continuar = False
print("Gracias por usar el sistema de soporte. Vuelva pronto. ")