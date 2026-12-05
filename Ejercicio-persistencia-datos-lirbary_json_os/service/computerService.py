from repository import repositoryComputos as repo

class ComputerService:
    def __init__(self):
        pass

    def getAll(self):
                
        return repo.cargar_datos() # Carga los datos del archivo JSON al iniciar la aplicación
    
    def create(self, computer):
        
        inventario = repo.cargar_datos()
        inventario.append(computer)
        repo.guardar_datos(inventario)