import customtkinter as ctk
from tkinter import messagebox
import pandas as pd
import matplotlib.pyplot as plt

ctk.set_appearance_mode("dark")

ventana = ctk.CTk()
ventana.title("Sistema Estadístico")
ventana.geometry("900x600")

datos = None  # 👈 importante

titulo = ctk.CTkLabel(ventana, text="Sistema de Análisis de Datos", font=("Arial", 30))
titulo.pack(pady=20)

# ---------------- FUNCIONES ----------------

def cargar_csv():
    global datos
    try:
        datos = pd.read_csv("datoss.csv")
        messagebox.showinfo("CSV", "CSV cargado correctamente")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def grafica1():
    if datos is None:
        messagebox.showerror("Error", "Primero carga el CSV")
        return

    plt.bar(datos["Mes"], datos["Ventas"])
    plt.title("Ventas por Mes")
    plt.xlabel("Mes")
    plt.ylabel("Ventas")
    plt.show()

def grafica2():
    if datos is None:
        messagebox.showerror("Error", "Primero carga el CSV")
        return

    plt.plot(datos["Mes"], datos["Ventas"])
    plt.title("Tendencia de Ventas")
    plt.xlabel("Mes")
    plt.ylabel("Ventas")
    plt.show()

def filtro():

    if datos is None:
        messagebox.showerror("Error", "Primero carga el CSV")
        return

    filtrado = datos.head(5)
    messagebox.showinfo("Filtro", str(filtrado))
    if datos is None:
        messagebox.showerror("Error", "Primero carga el CSV")
        return

    filtrado = datos.head(5)
    messagebox.showinfo("Filtro", str(filtrado))

def exportar():
    if datos is None:
        messagebox.showerror("Error", "Primero carga el CSV")
        return

    datos.to_excel("reporte.xlsx", index=False)
    messagebox.showinfo("Excel", "Exportado correctamente")

def acerca_de():
    messagebox.showinfo(
        "Acerca de",
        "Sistema de análisis de datos\n\nHecho por: Camila\nLibrerías: pandas, matplotlib, customtkinter"
    )

def salir():
    if messagebox.askyesno("Salir", "¿Seguro?"):
        ventana.destroy()

# ---------------- BOTONES ----------------

ctk.CTkButton(ventana, text="Cargar CSV", command=cargar_csv).pack(pady=10)
ctk.CTkButton(ventana, text="Gráfica Barras", command=grafica1).pack(pady=10)
ctk.CTkButton(ventana, text="Gráfica Línea", command=grafica2).pack(pady=10)
ctk.CTkButton(ventana, text="Filtrar", command=filtro).pack(pady=10)
ctk.CTkButton(ventana, text="Exportar Excel", command=exportar).pack(pady=10)
ctk.CTkButton(ventana, text="Acerca de", command=acerca_de).pack(pady=10)
ctk.CTkButton(ventana, text="Salir", fg_color="red", command=salir).pack(pady=20)

ventana.mainloop()