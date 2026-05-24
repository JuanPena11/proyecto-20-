import tkinter as tk
from tkinter import messagebox
import sqlite3

# Base de datos
conn = sqlite3.connect("turnos.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS turnos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    fecha TEXT,
    hora TEXT
)
""")
conn.commit()

# Funciones
def turno_existe(fecha, hora):
    cursor.execute("SELECT * FROM turnos WHERE fecha=? AND hora=?", (fecha, hora))
    return cursor.fetchone()

def agregar_turno():
    nombre = entry_nombre.get()
    fecha = entry_fecha.get()
    hora = entry_hora.get()

    if not nombre or not fecha or not hora:
        messagebox.showwarning("Error", "Todos los campos son obligatorios")
        return

    if turno_existe(fecha, hora):
        messagebox.showwarning("Error", "Ese horario ya está ocupado")
        return

    cursor.execute("INSERT INTO turnos (nombre, fecha, hora) VALUES (?, ?, ?)", (nombre, fecha, hora))
    conn.commit()

    messagebox.showinfo("Éxito", "Turno agregado")
    limpiar()
    mostrar_turnos()

def mostrar_turnos():
    lista.delete(0, tk.END)
    cursor.execute("SELECT * FROM turnos ORDER BY fecha, hora")
    for t in cursor.fetchall():
        lista.insert(tk.END, f"{t[1]} - {t[2]} {t[3]}")

def eliminar_turno():
    seleccion = lista.curselection()
    if not seleccion:
        messagebox.showwarning("Error", "Seleccione un turno")
        return

    index = seleccion[0]
    cursor.execute("SELECT id FROM turnos ORDER BY fecha, hora")
    ids = cursor.fetchall()

    cursor.execute("DELETE FROM turnos WHERE id=?", (ids[index][0],))
    conn.commit()

    mostrar_turnos()
    messagebox.showinfo("Eliminado", "Turno eliminado")

def limpiar():
    entry_nombre.delete(0, tk.END)
    entry_fecha.delete(0, tk.END)
    entry_hora.delete(0, tk.END)

# Interfaz
root = tk.Tk()
root.title("Sistema de Turnos")
root.geometry("400x450")

tk.Label(root, text="Nombre").pack()
entry_nombre = tk.Entry(root)
entry_nombre.pack()

tk.Label(root, text="Fecha (YYYY-MM-DD)").pack()
entry_fecha = tk.Entry(root)
entry_fecha.pack()

tk.Label(root, text="Hora (HH:MM)").pack()
entry_hora = tk.Entry(root)
entry_hora.pack()

tk.Button(root, text="Agregar Turno", command=agregar_turno).pack(pady=5)
tk.Button(root, text="Eliminar Turno", command=eliminar_turno).pack(pady=5)

lista = tk.Listbox(root)
lista.pack(fill=tk.BOTH, expand=True)

mostrar_turnos()

root.mainloop()