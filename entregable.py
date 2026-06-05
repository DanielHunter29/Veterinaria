from abc import ABC, abstractmethod

#Clase Mascota
class Mascota():
    def __init__(self, nombre, especie, edad, peso):
        self.__nombre = nombre
        self.__especie = especie
        self.__edad = edad
        self.__peso = peso

    def get_nombre(self):
        return self.__nombre

    def mostrar_info(self):
        print("---Mascota---")
        print(f"{self.__nombre} es un {self.__especie}, de {self.__edad} y {self.__peso} KG")



# Clase Personas y sus heredaciones
class Persona(ABC):
    def __init__(self, nombre, documento):
        self.__nombre = nombre
        self.__documento = documento
    
    @abstractmethod
    def mostrar_rol(self):
        pass

    def get_nombre(self):
        return self.__nombre

class Veterinario(Persona):
    def __init__(self,nombre,documento, especialidad):
        super().__init__(nombre, documento)
        self.__especialidad = especialidad
    
    def get_especialidad(self):
        return self.__especialidad

    def mostrar_rol(self):
        print(f"Rol: Veterinario(a) -{self.get_nombre()} - Especialidad: {self.get_especialidad()}")
    
    def atender_mascotas(self, mascota):
        return (f"El veterinario {self.get_nombre()} esta atendiendo a {mascota.get_nombre()}")
class Recepcionista(Persona):
    def __init__(self, nombre, documento):
        super().__init__(nombre, documento)
    
    def mostrar_rol(self):
        print(f"Rol: Recepcionista - {self.get_nombre()}")

    def registrar_cliente(self, nombre, cedula, telefono):
            cliente = Cliente(nombre, cedula, telefono)
            return cliente


class Cliente(Persona):
    def __init__(self,nombre,documento, telefono):
        super().__init__(nombre, documento)
        self.__telefono = telefono
        self.__lista_mascotas = []

    def get_lista_mascotas(self):
        return self.__lista_mascotas

    def mostrar_rol(self):
        print(f"Rol: Cliente - {self.get_nombre()}")

    def agregar_mascotas(self, mascota :Mascota):
        self.__lista_mascotas.append(mascota)
        print("Mascota agregada exitosamente")
    
    def mostrar_mascotas(self):
        print("----- Mostrar Mascotas -----")
        for i, mascota in enumerate(self.get_lista_mascotas(), start=1):
            print(f"{i}.")
            mascota.mostrar_info()


#Clase Meotdo de pago
class MetodoPago(ABC):

    @abstractmethod
    def procesar_pago(self, monto):
        pass

class PagoEfectivo(MetodoPago):
    def procesar_pago(self, monto):
        return f"Pago en efectivo procesado por {monto}."
    
class PagoTarjeta(MetodoPago):
    def procesar_pago(self, monto):
        return f"Pago con tarjeta procesado por {monto}."

class PagoTransferencia(MetodoPago):
    def procesar_pago(self, monto):
        return f"Pago con tranferencia por {monto}."
    


#Clase Tratamiento
class Tratamiento():
    def __init__(self, nombre, costo, duracion_dias):
        self.nombre = nombre
        self.costo = costo
        self.duracion = duracion_dias
    
    def mostrar_tratamiento(self):
        print(f"---- Tratamiento {self.nombre} ----")
        print(f"Costo: {self.costo}, Dias del tratamiento {self.duracion}")
    

#Clase Consulta
class Consulta():
    def __init__(self, mascota: Mascota, veterinario: Veterinario, motivo):
        self.mascota = mascota
        self.veterinario = veterinario
        self.motivo = motivo
        self.diagnostico = "Por definir"
        self.lista_tratamientos = []

    def crear_tratamiento(self, nombre, costo, duracion_dias):
        nuevo_tratamiento = Tratamiento(nombre, costo, duracion_dias)
        self.lista_tratamientos.append(nuevo_tratamiento)
    def mostrar_resumen(self):
        print(f"{self.mascota.get_nombre()} fue revisado por {self.veterinario.get_nombre()}")
        print(f"El motivo de la consulta fue {self.motivo} y el diagnostico fue {self.diagnostico}")

    def calcular_costo_consulta(self):
        return sum(precio.costo for precio in self.lista_tratamientos) + 50


#Clase Factura
class Factura():
    def __init__(self, consulta: Consulta):
        self.consulta = consulta
        self.subtotal = consulta.calcular_costo_consulta()
        self.impuesto = self.subtotal * 0.19
        self.total = self.impuesto + self.subtotal

    def calcular_total(self):
        return self.total

    def pagar(self, metodoPago: MetodoPago):
        print("\nGenerando factura....")
        print(f"Subtotal: ${self.subtotal:.2f}")
        print(f"Impuesto (19%): ${self.impuesto:.2f}")
        print(f"Total a pagar: ${self.total:.2f}")
        print(metodoPago.procesar_pago(self.total))

def main():
    lista_cliente = []
    lista_veterinarios = []
    recepcionista = Recepcionista("Sara", 1009485699)
    while True:
        print("---- MENU ----")
        print("1. Crear un cliente: ")
        print("2. Agregar Mascota: ")
        print("3. Crear Veterinario: ")
        print("4. Crear Consulta: ")
        print("5. Salir")
        opcion1 = input("Selecciona una opcion: ")
        if opcion1 == "1":
            nCliente = input("Ingresa nombre el nombre del cliente: ")
            ccCliente = int(input("Ingresa cedula del cliente: "))
            telCliente = int(input("Ingresa el numero de telefono: "))
            nuevo_cliente = recepcionista.registrar_cliente(nCliente, ccCliente, telCliente)
            lista_cliente.append(nuevo_cliente)
            print("Creado con exito")
        elif opcion1 == "2":
            while True:
                print("Clientes existentes: ")
                for i, mostrar_cliente1 in enumerate(lista_cliente, start = 1):
                    print(f"{i}. {mostrar_cliente1.get_nombre()}")

                seleccion_cliente = int(input("Selecciona un cliente: "))
                cliente_actual = lista_cliente[seleccion_cliente - 1]

                nMascota = input("Ingresa nombre el nombre de la mascota: ")
                eMascota = input("Ingresa la especie de la mascota: ")
                edadMascota = input("Ingresa la edad de la mascota: ")
                pMascota =  input("Ingrese el peso de la mascota: ")

                mascota = Mascota(nMascota, eMascota, edadMascota, pMascota)
                print("Creado con exito")
                cliente_actual.agregar_mascotas(mascota)
                
                print("Vas agregar otra mascota?: 1. SI // 2. NO")
                opcion2 = input("Selecciona una opcion: ")
                if opcion2 != "1":
                    break

        elif opcion1 == "3":
            nVeterinario = input("Ingresa nombre del veterinario: ")
            ccVeterinario = input("Ingresa la cedula del veterinario: ")
            eVeterinario = input("Ingresa la especialidad del veterinario: ")

            veterinario = Veterinario(nVeterinario, ccVeterinario, eVeterinario)
            lista_veterinarios.append(veterinario)
            print("Creado con exito")
        
        elif opcion1 == "4":
                print("\n--- Selecciona el cliente ---")
                for i, mostrar_cliente1 in enumerate(lista_cliente, start = 1):
                    print(f"{i}. {mostrar_cliente1.get_nombre()}")
                sel_c = int(input("Número de cliente: "))
                cliente_sel = lista_cliente[sel_c - 1]

                print("\n--- Selecciona la mascota ---")
                for i, mostrar_mascota1 in enumerate(cliente_sel.get_lista_mascotas(), start = 1):
                    print(f"{i}. {mostrar_mascota1.get_nombre()}")
                sel_m = int(input("Número de mascota: "))
                mascota_sel = cliente_sel.get_lista_mascotas()[sel_m - 1]

                print("Selecciona el veterinario: ")
                for i, mostrar_veterinario1 in enumerate(lista_veterinarios, start = 1):
                    print(f"{i}. {mostrar_veterinario1.get_nombre()}")
                sel_v = int(input("Número de veterinario: "))
                veterinario_sel = lista_veterinarios[sel_v - 1]

                motivo = input("\nIngresa el motivo de la consulta: ")

                consulta = Consulta(mascota_sel, veterinario_sel, motivo)
                consulta.diagnostico = input("Ingresa el diagnostico final: ")

                print("\nAsignando medicamento general por defecto...")
                consulta.crear_tratamiento("Analgésico", 25.0, 5)

                consulta.mostrar_resumen()
                factura = Factura(consulta)
                while True:
                    print("1. Pagar con Efectivo")
                    print("2. Pagar con Tarjeta")
                    print("3. Pagar con Transferencia")
                    print("4. Volver al menú principal")
                    print("\n--- Métodos de Pago Disponibles ---")
                    opc_pago = input("Selecciona una opción de pago: ")

                    if opc_pago == "1":
                        factura.pagar(PagoEfectivo())
                        break
                    elif opc_pago == "2":
                        factura.pagar(PagoTarjeta())
                        break
                    elif opc_pago == "3":
                        factura.pagar(PagoTransferencia())
                        break
                    elif opc_pago == "4":
                        break
                    else:
                        print("Opción inválida.")

        elif opcion1 == "5":
            print("Saliendo del sistema...")
            break
main()