import csv
import os
from datetime import datetime
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr

# Inicializamos la app
app = FastAPI(title="Preventa - Sonorización Literaria")

# Montamos la carpeta estática para servir el HTML
app.mount("/static", StaticFiles(directory="static"), name="static")

# Ruta del archivo de persistencia
CSV_FILE = "usuarios.csv"

# Si el CSV no existe, lo creamos y le añadimos las cabeceras
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["email", "fecha_registro"])

# Modelo de Pydantic para validar la entrada
class Suscriptor(BaseModel):
    email: EmailStr

@app.get("/")
async def serve_landing_page():
    """Sirve la página principal (frontend)."""
    return FileResponse("static/index.html")

@app.post("/api/suscribir")
async def registrar_usuario(suscriptor: Suscriptor):
    """Recibe el correo validado y lo guarda en el CSV."""
    try:
        # Guardamos en el CSV (modo 'a' para hacer append)
        with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # Guardamos el correo y la fecha/hora actual
            writer.writerow([suscriptor.email, datetime.now().isoformat()])
            
        return {"mensaje": "¡Registro exitoso! Te notificaremos cuando el sistema esté desplegado."}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error interno al procesar el registro.")