from service import computerService

class Main:
    
    def __init__(self):
        
        print()

        self.listComputers = [] # lista que almacena los objetos de tipo Computer
        self.load_data = [] # Carga los datos del archivo JSON al iniciar la aplicación
        
        self.serviceComputer = computerService.ComputerService()
        
        self.load_data = self.serviceComputer.getAll() # Carga los datos del archivo JSON al iniciar la aplicación
        
        for comp in self.load_data:
            print(f"Serial: {comp.get('serial')}, Modelo: {comp.get('modelo')}, Precio: {comp.get('precio')}")
            
                          
Main()