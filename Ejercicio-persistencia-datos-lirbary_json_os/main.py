from service import computerService

class Main:
    
    serviceComputer = computerService.ComputerService()
    
    def __init__(self):
        
        while True:
        
            print("Bienvenido al sistema de inventario de computadoras.")
            print("Seleccione una opción:")
            print("1. Agregar computadora")
            print("2. Mostrar inventario")
            print("3. Salir")
        
            seleccion = input()
        
            switcher = {
                "1": self.agregar_computadora,
                "2": self.mostrar_inventario,
                "3": exit
            }
        
            if seleccion in switcher:
                switcher[seleccion]()
            else:
                print("Opción no válida.")
            
    def agregar_computadora(self):
        
        print("Ingresa los datos de la computadora:")
        print("Serial: ") 
        serial = input()
        print("Modelo: ") 
        modelo = input()
        print("Precio: ") 
        precio = input()
        
        if type(serial) is not str or len(serial.strip()) == 0:
            print("Error: El serial debe ser una cadena no vacía.")
            return

        if type(modelo) is not str or len(modelo.strip()) == 0:
            print("Error: El modelo debe ser una cadena no vacía.")
            return

        if not precio.isdigit():
            print("Error: El precio debe ser un número.")
            return

        precio = float(precio)

        if not isinstance(precio, (int, float)):
            print("Error: El precio debe ser un número.")
            return
        
        computer = {
            "serial": serial,
            "modelo": modelo,
            "precio": precio
        }
        
        self.serviceComputer.create(computer)
        
    def mostrar_inventario(self):
        
        self.inventario = self.serviceComputer.getAll()
        
        if not self.inventario:
            print("El inventario está vacío.")
            return
        
        print("Inventario de computadoras:")
        for comp in self.inventario:
            print(f"\nSerial: {comp.get('serial')}, \nModelo: {comp.get('modelo')}, \nPrecio: {comp.get('precio')} \n")
                         
Main()