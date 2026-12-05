import json
import os
import os
from dotenv import load_dotenv

load_dotenv()
ARCHIVO = os.getenv("RUTA_INVENTARIO", "inventario.json")

def cargar_datos():
    if not os.path.exists(ARCHIVO):
        return []
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_datos(inventario):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(inventario, f, indent=4, ensure_ascii=False)