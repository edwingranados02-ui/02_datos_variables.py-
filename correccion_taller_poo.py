#Taller archivos-POO
# Ejercicio 1. Registro y consulta de equipos tecnológicos 

# Clase Equipo: almacena los datos de cada equipo y calcula su valor total.
# class Equipo:
#     def __init__(self, nombre, cantidad, valor_unitario):
#         self.nombre = nombre
#         self.cantidad = cantidad
#         self.valor_unitario = valor_unitario

#     def calcular_valor_total(self):
#         return self.cantidad * self.valor_unitario


# # Registro: solicita los datos de cuatro equipos y crea un objeto para cada uno.
# equipos = []

# for numero in range(4):
#     print("\nEquipo", numero + 1)
#     nombre = input("Nombre del equipo: ")
#     cantidad = int(input("Cantidad disponible: "))
#     valor_unitario = int(input("Valor unitario: "))
#     equipo = Equipo(nombre, cantidad, valor_unitario)
#     equipos.append(equipo)


# # Escritura: guarda los datos de cada objeto en equipos.txt, separados por comas.
# archivo = open("equipos.txt", "w", encoding="utf-8")

# for equipo in equipos:
#     linea = equipo.nombre + "," + str(equipo.cantidad) + "," + str(equipo.valor_unitario)
#     archivo.write(linea + "\n")

# archivo.close()
# print("\nLos datos se guardaron en equipos.txt")


# # Lectura: vuelve a abrir el archivo, convierte los números y reconstruye los objetos.
# archivo = open("equipos.txt", "r", encoding="utf-8")
# equipos_leidos = []

# for linea in archivo:
#     datos = linea.strip().split(",")
#     nombre = datos[0]
#     cantidad = int(datos[1])
#     valor_unitario = int(datos[2])
#     equipo = Equipo(nombre, cantidad, valor_unitario)
#     equipos_leidos.append(equipo)

# archivo.close()


# # Consulta: calcula el total por equipo y muestra solo los que superan $2.000.000.
# print("\nEquipos cuyo valor total supera $2.000.000:")

# for equipo in equipos_leidos:
#     valor_total = equipo.calcular_valor_total()
#     if valor_total > 2000000:
#         print(equipo.nombre, "- Valor total: $", valor_total)


# # Suma final: calcula y muestra el valor total de todos los equipos registrados.
# total_general = 0

# for equipo in equipos_leidos:
#     total_general = total_general + equipo.calcular_valor_total()

# print("\nValor total de todos los equipos: $", total_general)




# Ejercicio 2. Sistema de dispositivos con Programación Orientada a Objetos



# Clase base: guarda los datos comunes de cualquier dispositivo.
class Dispositivo:
    def __init__(self, nombre, marca, precio):
        self.nombre = nombre
        self.marca = marca
        self.precio = precio

    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Marca:", self.marca)
        print("Precio:", self.precio)

    def calcular_precio_con_descuento(self, porcentaje_descuento):
        descuento = self.precio * porcentaje_descuento
        return self.precio - descuento


# Clase hija: hereda de Dispositivo y agrega memoria RAM y estado encapsulado.
class Computador(Dispositivo):
    def __init__(self, nombre, marca, precio, memoria_ram, estado):
        super().__init__(nombre, marca, precio)
        self.memoria_ram = memoria_ram
        self.__estado = "Disponible"
        self.cambiar_estado(estado)

    def consultar_estado(self):
        return self.__estado

    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado == "Disponible" or nuevo_estado == "Prestado":
            self.__estado = nuevo_estado
            return True
        else:
            print('Estado inválido. Use "Disponible" o "Prestado".')
            return False

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print("Memoria RAM:", self.memoria_ram, "GB")
        print("Estado:", self.consultar_estado())

    def tiene_16_gb_o_mas(self):
        return self.memoria_ram >= 16


# Creamos dos objetos Computador con sus datos iniciales.
computador1 = Computador("Portátil", "Dell", 2500000, 16, "Disponible")
computador2 = Computador("Escritorio", "HP", 1800000, 8, "Disponible")


# Mostramos la información completa de ambos computadores.
print("Información del computador 1:")
computador1.mostrar_informacion()

print("\nInformación del computador 2:")
computador2.mostrar_informacion()


# Comprobamos cuáles computadores tienen al menos 16 GB de RAM.
print("\n¿El computador 1 tiene 16 GB o más?", computador1.tiene_16_gb_o_mas())
print("¿El computador 2 tiene 16 GB o más?", computador2.tiene_16_gb_o_mas())


# Cambiamos el estado del primer computador y consultamos el nuevo estado.
print("\nCambiando el estado del computador 1 a Prestado:")
computador1.cambiar_estado("Prestado")
print("Estado actual:", computador1.consultar_estado())


# Intentamos asignar un estado no permitido y comprobamos que no cambió.
print("\nIntentando asignar el estado En reparación:")
computador1.cambiar_estado("En reparación")
print("Estado después del intento:", computador1.consultar_estado())


# Calculamos el precio del segundo computador con un 10 % de descuento.
porcentaje_descuento = 0.10
precio_con_descuento = computador2.calcular_precio_con_descuento(porcentaje_descuento)
print("\nPrecio del computador 2 con 10% de descuento:", precio_con_descuento)

#fin



