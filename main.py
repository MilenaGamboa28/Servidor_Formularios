# main.py
import mysql.connector
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Gestión Académica")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ✅ En producción cámbialo por el origen real
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------------
# 🔗 CONEXIÓN A MYSQL
# -------------------------------------------------------
def get_conn():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="12345678",  # 🔐 Ajusta según tu configuración
            database="clases"
        )
        return conn
    except mysql.connector.Error as e:
        raise HTTPException(status_code=500, detail=f"Error de conexión a MySQL: {str(e)}")

# -------------------------------------------------------
# 🧑‍🏫 MODELOS DE DATOS
# -------------------------------------------------------
class Docente(BaseModel):
    id: Optional[int] = None
    nombres: str
    apellidos: str
    tipo_documento: str
    sexo: str
    asignatura: str
    universidad: str

class Estudiante(BaseModel):
    id: Optional[int] = None
    nombres: str
    apellidos: str
    tipo_documento: str
    sexo: str
    carrera: str
    universidad: str

class Futbolista(BaseModel):
    id: Optional[int] = None
    nombre: str
    apellido: str
    edad: int
    posicion: str
    equipo: str
    nacionalidad: str

class Persona(BaseModel):
    id: Optional[int] = None
    nombres: str
    apellidos: str
    tipo_documento: Optional[str] = None
    numero_documento: Optional[str] = None
    sexo: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    direccion: Optional[str] = None

# -------------------------------------------------------
# 🧩 CRUD DOCENTES
# -------------------------------------------------------
@app.get("/docentes", response_model=List[Docente])
def listar_docentes():
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM docentes")
    data = cur.fetchall()
    cur.close(); conn.close()
    return data

@app.post("/docentes")
def crear_docente(docente: Docente):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO docentes (nombres, apellidos, tipo_documento, sexo, asignatura, universidad)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (docente.nombres, docente.apellidos, docente.tipo_documento, docente.sexo, docente.asignatura, docente.universidad))
    conn.commit()
    cur.close(); conn.close()
    return {"mensaje": "✅ Docente creado con éxito"}

@app.put("/docentes/{id}")
def actualizar_docente(id: int, docente: Docente):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        UPDATE docentes 
        SET nombres=%s, apellidos=%s, tipo_documento=%s, sexo=%s, asignatura=%s, universidad=%s
        WHERE id=%s
    """, (docente.nombres, docente.apellidos, docente.tipo_documento, docente.sexo, docente.asignatura, docente.universidad, id))
    conn.commit()
    if cur.rowcount == 0:
        cur.close(); conn.close()
        raise HTTPException(status_code=404, detail="Docente no encontrado")
    cur.close(); conn.close()
    return {"mensaje": "✏️ Docente actualizado"}

@app.delete("/docentes/{id}")
def eliminar_docente(id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM docentes WHERE id=%s", (id,))
    conn.commit()
    if cur.rowcount == 0:
        cur.close(); conn.close()
        raise HTTPException(status_code=404, detail="Docente no encontrado")
    cur.close(); conn.close()
    return {"mensaje": "🗑️ Docente eliminado"}

# -------------------------------------------------------
# 🎓 CRUD ESTUDIANTES
# -------------------------------------------------------
@app.get("/estudiantes", response_model=List[Estudiante])
def listar_estudiantes():
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM estudiantes")
    data = cur.fetchall()
    cur.close(); conn.close()
    return data

@app.post("/estudiantes")
def crear_estudiante(estudiante: Estudiante):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO estudiantes (nombres, apellidos, tipo_documento, sexo, carrera, universidad)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (estudiante.nombres, estudiante.apellidos, estudiante.tipo_documento, estudiante.sexo, estudiante.carrera, estudiante.universidad))
    conn.commit()
    cur.close(); conn.close()
    return {"mensaje": "✅ Estudiante creado con éxito"}

@app.put("/estudiantes/{id}")
def actualizar_estudiante(id: int, estudiante: Estudiante):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        UPDATE estudiantes 
        SET nombres=%s, apellidos=%s, tipo_documento=%s, sexo=%s, carrera=%s, universidad=%s
        WHERE id=%s
    """, (estudiante.nombres, estudiante.apellidos, estudiante.tipo_documento, estudiante.sexo, estudiante.carrera, estudiante.universidad, id))
    conn.commit()
    if cur.rowcount == 0:
        cur.close(); conn.close()
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    cur.close(); conn.close()
    return {"mensaje": "✏️ Estudiante actualizado"}

@app.delete("/estudiantes/{id}")
def eliminar_estudiante(id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM estudiantes WHERE id=%s", (id,))
    conn.commit()
    if cur.rowcount == 0:
        cur.close(); conn.close()
        raise HTTPException(status_code=404, detail="Estudiante no encontrado")
    cur.close(); conn.close()
    return {"mensaje": "🗑️ Estudiante eliminado"}

# -------------------------------------------------------
# ⚽ CRUD FUTBOLISTAS
# -------------------------------------------------------
@app.get("/futbolistas", response_model=List[Futbolista])
def listar_futbolistas():
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM futbolistas")
    data = cur.fetchall()
    cur.close(); conn.close()
    return data

@app.post("/futbolistas")
def crear_futbolista(f: Futbolista):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO futbolistas (nombre, apellido, edad, posicion, equipo, nacionalidad)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (f.nombre, f.apellido, f.edad, f.posicion, f.equipo, f.nacionalidad))
    conn.commit()
    cur.close(); conn.close()
    return {"mensaje": "✅ Futbolista creado con éxito"}

@app.put("/futbolistas/{id}")
def actualizar_futbolista(id: int, f: Futbolista):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        UPDATE futbolistas 
        SET nombre=%s, apellido=%s, edad=%s, posicion=%s, equipo=%s, nacionalidad=%s
        WHERE id=%s
    """, (f.nombre, f.apellido, f.edad, f.posicion, f.equipo, f.nacionalidad, id))
    conn.commit()
    if cur.rowcount == 0:
        cur.close(); conn.close()
        raise HTTPException(status_code=404, detail="Futbolista no encontrado")
    cur.close(); conn.close()
    return {"mensaje": "✏️ Futbolista actualizado"}

@app.delete("/futbolistas/{id}")
def eliminar_futbolista(id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM futbolistas WHERE id=%s", (id,))
    conn.commit()
    if cur.rowcount == 0:
        cur.close(); conn.close()
        raise HTTPException(status_code=404, detail="Futbolista no encontrado")
    cur.close(); conn.close()
    return {"mensaje": "🗑️ Futbolista eliminado"}

# -------------------------------------------------------
# 🧍 CRUD PERSONAS
# -------------------------------------------------------
@app.get("/personas", response_model=List[Persona])
def listar_personas():
    conn = get_conn()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM personas")
    data = cur.fetchall()
    cur.close(); conn.close()
    return data

@app.post("/personas")
def crear_persona(p: Persona):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO personas (nombres, apellidos, tipo_documento, numero_documento, sexo, telefono, correo, direccion)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, (p.nombres, p.apellidos, p.tipo_documento, p.numero_documento, p.sexo, p.telefono, p.correo, p.direccion))
    conn.commit()
    cur.close(); conn.close()
    return {"mensaje": "✅ Persona creada con éxito"}

@app.put("/personas/{id}")
def actualizar_persona(id: int, p: Persona):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        UPDATE personas 
        SET nombres=%s, apellidos=%s, tipo_documento=%s, numero_documento=%s, sexo=%s, telefono=%s, correo=%s, direccion=%s
        WHERE id=%s
    """, (p.nombres, p.apellidos, p.tipo_documento, p.numero_documento, p.sexo, p.telefono, p.correo, p.direccion, id))
    conn.commit()
    if cur.rowcount == 0:
        cur.close(); conn.close()
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    cur.close(); conn.close()
    return {"mensaje": "✏️ Persona actualizada"}

@app.delete("/personas/{id}")
def eliminar_persona(id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("DELETE FROM personas WHERE id=%s", (id,))
    conn.commit()
    if cur.rowcount == 0:
        cur.close(); conn.close()
        raise HTTPException(status_code=404, detail="Persona no encontrada")
    cur.close(); conn.close()
    return {"mensaje": "🗑️ Persona eliminada"}

# -------------------------------------------------------
# 🔁 ENTRYPOINT
# -------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)
