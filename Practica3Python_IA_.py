import tkinter as tk
from tkinter import messagebox

COLOR_FONDO = "#960018"

def radioButton_Selected():
    sel = rbSeleccion.get()

    tbCelsius.config(state="disabled")
    tbFahrenheit.config(state="disabled")
    tbKelvin.config(state="disabled")

    if sel == "Celsius":
        tbCelsius.config(state="normal")
    elif sel == "Kelvin":
        tbKelvin.config(state="normal")
    elif sel == "Fahrenheit":
        tbFahrenheit.config(state="normal")


def btnCalcular_Click():
    try:
        if rbSeleccion.get() == "Celsius":
            celsius = float(tbCelsius.get())

            # limpiar resultados
            tbFahrenheit.config(state="normal")
            tbKelvin.config(state="normal")
            tbFahrenheit.delete(0, tk.END)
            tbKelvin.delete(0, tk.END)

            f = (celsius * 9/5) + 32
            k = celsius + 273.15

            tbFahrenheit.insert(0, round(f, 2))
            tbKelvin.insert(0, round(k, 2))

            tbFahrenheit.config(state="disabled")
            tbKelvin.config(state="disabled")

        elif rbSeleccion.get() == "Kelvin":
            kelvin = float(tbKelvin.get())

            tbCelsius.config(state="normal")
            tbFahrenheit.config(state="normal")
            tbCelsius.delete(0, tk.END)
            tbFahrenheit.delete(0, tk.END)

            c = kelvin - 273.15
            f = (c * 9/5) + 32

            tbCelsius.insert(0, round(c, 2))
            tbFahrenheit.insert(0, round(f, 2))

            tbCelsius.config(state="disabled")
            tbFahrenheit.config(state="disabled")

        elif rbSeleccion.get() == "Fahrenheit":
            f = float(tbFahrenheit.get())

            tbCelsius.config(state="normal")
            tbKelvin.config(state="normal")
            tbCelsius.delete(0, tk.END)
            tbKelvin.delete(0, tk.END)

            c = (f - 32) * 5/9
            k = c + 273.15

            tbCelsius.insert(0, round(c, 2))
            tbKelvin.insert(0, round(k, 2))

            tbCelsius.config(state="disabled")
            tbKelvin.config(state="disabled")

        else:
            messagebox.showwarning(
                "Temperatura",
                "Seleccione una temperatura"
            )

    except ValueError:
        messagebox.showerror("Error", "Ingrese un numero valido.")


def btnLimpiar_Click():
    tbKelvin.delete(0, tk.END)
    tbCelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)

    rbSeleccion.set("")

    tbCelsius.config(state="normal")
    tbFahrenheit.config(state="normal")
    tbKelvin.config(state="normal")


ventana = tk.Tk()
ventana.title("Actividad 03 - Conversor Temperatura")
ventana.geometry("350x400")
ventana.configure(bg=COLOR_FONDO)

rbSeleccion = tk.StringVar(value="")

gb = tk.LabelFrame(
    ventana,
    text="Seleccione Temperatura de Entrada:",
    padx=12,
    pady=10,
    bg=COLOR_FONDO,
    fg="white"
)
gb.pack(pady=10)

tk.Radiobutton(gb, text="Celsius", value="Celsius",
               variable=rbSeleccion, command=radioButton_Selected,
               bg=COLOR_FONDO, fg="white",
               selectcolor=COLOR_FONDO).grid(row=0, column=0)

tk.Radiobutton(gb, text="Fahrenheit", value="Fahrenheit",
               variable=rbSeleccion, command=radioButton_Selected,
               bg=COLOR_FONDO, fg="white",
               selectcolor=COLOR_FONDO).grid(row=0, column=1)

tk.Radiobutton(gb, text="Kelvin", value="Kelvin",
               variable=rbSeleccion, command=radioButton_Selected,
               bg=COLOR_FONDO, fg="white",
               selectcolor=COLOR_FONDO).grid(row=0, column=2)


tk.Label(ventana, text="Temp. en Celsius:",
         font=("Segoe UI", 10, "bold"),
         bg=COLOR_FONDO, fg="white").pack()

tbCelsius = tk.Entry(ventana, width=18, justify="center")
tbCelsius.pack()

tk.Label(ventana, text="Temp. en Fahrenheit:",
         font=("Segoe UI", 10, "bold"),
         bg=COLOR_FONDO, fg="white").pack()

tbFahrenheit = tk.Entry(ventana, width=18, justify="center")
tbFahrenheit.pack()

tk.Label(ventana, text="Temp. en Kelvin:",
         font=("Segoe UI", 10, "bold"),
         bg=COLOR_FONDO, fg="white").pack()

tbKelvin = tk.Entry(ventana, width=18, justify="center")
tbKelvin.pack()

tk.Button(ventana, text="Calcular", width=12,
          bg="#7CFC00", command=btnCalcular_Click).pack(pady=5)

tk.Button(ventana, text="Limpiar", width=12,
          bg="#FF3030", fg="white",
          command=btnLimpiar_Click).pack()

ventana.mainloop()
