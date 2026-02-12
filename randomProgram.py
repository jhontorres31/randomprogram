from tkinter import *
from random import *
from PIL import ImageTk, Image
import time
import threading

# Iniciar tkinter
aplicacion = Tk()

#icono de la ventana
icono = Image.open('colombia.png')
icono_tk = ImageTk.PhotoImage(icono)
aplicacion.wm_iconphoto(True,icono_tk)

# Tamaño de la ventana
#aplicacion.geometry("1020x630+0+0")
aplicacion.state('zoomed')

# Evitar maximizar
#aplicacion.resizable(0, 0)

# Título de la ventana
aplicacion.title("Consejo Nacional Electoral - Sorteos!")

# Color de fondo de la ventana
aplicacion.config(bg='gray')

#imagenes
imagen_pil = Image.open("cnelogo.svg")
size = (800, 100)
imagen_pil.thumbnail(size)
imagen_tk = ImageTk.PhotoImage(imagen_pil)

# Panel superior (sin cambios importantes para este ejemplo)
panel_superior = Frame(aplicacion, bd=1, relief=FLAT, bg='gray')
panel_superior.pack(side=TOP, pady=30)


# Panel medio (donde irá el botón)
panel_medio = Frame(aplicacion, bd=1, relief=FLAT, bg='gray')
panel_medio.pack(side=TOP, pady=10) # Añadimos un poco de espacio vertical

# Etiqueta título
etiqueta_titulo = Label(panel_superior,image=imagen_tk, bg='gray',width=500)
etiqueta_titulo.grid(row=1, column=1)

# Etiqueta para mostrar el número aleatorio
etiqueta_numero = Label(aplicacion, text="", fg='#1336A1', font=('Lucida Sans', 20, 'bold'), bg='gray')
etiqueta_numero.pack(pady=20) # Añadimos un poco de espacio vertical

etiqueta_ganador = Label(aplicacion, text="", fg='white', font=('Lucida Sans', 60, 'bold'), bg='gray')
etiqueta_ganador.pack(pady=20) # Añadimos un poco de espacio vertical

#cajas de ingresar Texto

caja_input1 = Entry(panel_superior, font=('Dosis', 15, 'bold'),justify='center', bd=1, width=30)
caja_input1.grid(row=2, column=1, pady=10)


caja_input2 = Entry(panel_superior, font=('Dosis', 15, 'bold'),justify='center', bd=1, width=30)
caja_input2.grid(row=3, column=1,  pady=10)

caja_input3 = Entry(panel_superior, font=('Dosis', 15, 'bold'),justify='center', bd=1, width=30)
caja_input3.grid(row=4, column=1, pady=10)

caja_input4 = Entry(panel_superior, font=('Dosis', 15, 'bold'),justify='center', bd=1, width=30)
caja_input4.grid(row=5, column=1, pady=10)

caja_input5 = Entry(panel_superior, font=('Dosis', 15, 'bold'),justify='center', bd=1, width=30)
caja_input5.grid(row=6, column=1, pady=10)



#funcion para capturar y generar datos
def capturar_datos():
    texto1 = caja_input1.get()
    texto2 = caja_input2.get()
    texto3 = caja_input3.get()
    texto4 = caja_input4.get()
    texto5 = caja_input5.get()

    numero_aleatorio = randint(1, 5)

    if numero_aleatorio == 1 and texto1 != "":

        etiqueta_numero.config(text=str('EL PARTIDO GANADOR ES: \n'))
        etiqueta_ganador.config(text=str(texto1))
        #caja_input1.delete(0, END)
    elif numero_aleatorio == 2 and texto2 != "":

        etiqueta_numero.config(text=str('EL PARTIDO GANADOR ES: \n'))
        etiqueta_ganador.config(text=str(texto2))
        #caja_input2.delete(0, END)
    elif numero_aleatorio == 3 and texto3 != "":

        etiqueta_numero.config(text=str('EL PARTIDO GANADOR ES: \n'))
        etiqueta_ganador.config(text=str(texto3))
        #caja_input3.delete(0, END)
    elif numero_aleatorio == 4 and texto4 != "":

        etiqueta_numero.config(text=str('EL PARTIDO GANADOR ES: \n'))
        etiqueta_ganador.config(text=str(texto4))
        #caja_input4.delete(0, END)
    elif numero_aleatorio == 5 and texto5 != "":

        etiqueta_numero.config(text=str('EL PARTIDO GANADOR ES: \n'))
        etiqueta_ganador.config(text=str(texto5))
        #caja_input5.delete(0, END)
    else:
        capturar_datos()


def limpiar_datos():

    '''caja_input1.delete(0, END)
    caja_input2.delete(0, END)
    caja_input3.delete(0, END)
    caja_input4.delete(0, END)
    caja_input5.delete(0, END)'''
    etiqueta_numero.config(text="")
    etiqueta_ganador.config(text="")

# --- Nueva función para la animación de conteo ---
'''def animar_conteo_regresivo():
    """Realiza la animación de cuenta regresiva antes de capturar datos."""
    # Deshabilitamos el botón principal mientras ocurre la cuenta
    boton.config(state=DISABLED)

    # Mostramos el conteo
    for i in range(3, 0, -1):
        etiqueta_ganador.config(text=str(i))
        time.sleep(1) # Pausa de 1 segundo



    # Ejecutamos la función principal
    capturar_datos()

    # Volvemos a habilitar el botón
    boton.config(state=NORMAL)

# --- Función que inicia el hilo ---
def iniciar_animacion_y_captura():
    """Crea y lanza un hilo para la animación de cuenta regresiva."""
    # Creamos un hilo que ejecutará la función animar_conteo_regresivo
    hilo_conteo = threading.Thread(target=animar_conteo_regresivo)
    hilo_conteo.start() # Iniciamos el hilo'''

# Botón que ahora llamará a la función que inicia el hilo
boton = Button(panel_medio, text='ELEGIR', fg='white', font=('Dosis', 12, 'bold'), bd=1, width=15,
               command=capturar_datos, bg="#5A9AE8") # Conectamos al nuevo comando
boton.grid(row=1, column=1, padx=10)

boton_limpiar = Button(panel_medio, text='LIMPIAR', fg='white', font=('Dosis', 12, 'bold'), bd=1, width=15,
                       command=limpiar_datos, bg="#5A9AE8")
boton_limpiar.grid(row=1, column=2, padx=10)

# Evitar que la pantalla se cierre
aplicacion.mainloop()