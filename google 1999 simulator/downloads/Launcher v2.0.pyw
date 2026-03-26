import string as st
import random as rn
import tkinter as tk
from tkinter import ttk
import pyperclip as pyp
from tkinter import messagebox
import webbrowser
import time

root = tk.Tk()
root.geometry("400x400")
root.title("Launcher v2.0")
root.configure(background="Khaki")

#Binarium
def fr1():
    frame1 = tk.Toplevel(root)
    frame1.title("Binarium")
    frame1.geometry("500x600")
    frame1.configure(background="Khaki")
    ttk.Label(frame1,text="Introduce el número")
    raw = tk.Entry(frame1)
    raw.pack(pady=5)

    def bn_dec():
        cadena_binaria = raw.get()
        try:
            valor_decimal = int(cadena_binaria, 2)
            tk.Label(frame1, text=f"Decimal: {valor_decimal}").pack()
        except ValueError:
            tk.Label(frame1, text="Error: Ingresa un número binario válido").pack()

    def dec_bn():
        processed = raw.get()
        final = int(processed)
        Bi= bin(final)
        ttk.Label(frame1, text=Bi).pack()
        tk.Button(frame1,text='copiar',command=pyp.copy(Bi)).pack()

    tk.Button(frame1,text="Binario ---> Decimal",command=bn_dec).pack()
    tk.Button(frame1,text="Decimal ---> Binario",command=dec_bn).pack()
    tk.Button(frame1, text="quit", command=frame1.destroy).pack()

#Security codes
def fr2():
    frame2 = tk.Toplevel(root)
    frame2.title("Security codes")
    frame2.geometry("500x600")
    frame2.configure(background="Khaki")
    def exe():
        letras = st.ascii_uppercase
        SecurityCode = rn.randint(0,999999)
        SecurityCharacter = rn.choice(letras)
        flag = f'{SecurityCode}{SecurityCharacter}'
        return flag

    def mostrar_mensaje_con_funcion():
        """Función que llama a otra para obtener el mensaje y lo muestra."""
        mensaje_a_mostrar = exe()
        pyp.copy(mensaje_a_mostrar)
        messagebox.showinfo("Generated Successfully", f'tu código ha sido copiado al portapapeles: {mensaje_a_mostrar}')
        
    tk.Button(frame2, text="Generate Security Code", command=mostrar_mensaje_con_funcion).pack()
    tk.Button(frame2, text="quit", command=frame2.destroy).pack()

#Password
def fr3():
    frame3 = tk.Toplevel(root)
    frame3.title("Password generator")
    frame3.geometry("500x600")
    frame3.configure(background="Khaki")
    Caracteres = ( st.ascii_letters + st.digits )

    ttk.Label(frame3, text='Cuantos caracteres quieres').pack()

    entry= ttk.Entry(frame3, width=30)
    entry.pack(pady=5)


    def printed():
        texto_entrada = entry.get()
        numero_entero = int(texto_entrada)
        letras_aleatorias = rn.choices(Caracteres, k=numero_entero)
        flag = "".join(letras_aleatorias)
        ttk.Label(frame3, text=flag).pack()
        texto_a_copiar = flag
        pyp.copy(texto_a_copiar)
        ttk.Label(frame3,text="").pack()
        ttk.Label(frame3,text="").pack()
        ttk.Label(frame3, text=f"Contraseña: '{texto_a_copiar}' copiado al portapapeles.").pack()

    tk.Button(frame3, text='Generate', command=printed).pack()
    tk.Button(frame3, text="quit", command=frame3.destroy).pack()

def help():
    messagebox.showinfo("Ayuda", "Esto es un lanzador de aplicaiones del sistema, es una app desarrollada para ayudarte a tener una gran serie de apps en un solo archivo")

def reference():
    resp = messagebox.askokcancel("contactar con nosotros"
        , "Se te redirigirá a nuestra página web que rellenando el formulario de ayuda puedes pedir la obtención de nuestras apps por si solas, \n\n ¿quieres continuar?")    
    if resp:
        webbrowser.open_new("https://sites.google.com/view/el-rincon-del-coding/inicio")
    else:
        time.sleep(0)



tk.Label(root, text="Launcher").pack()
tk.Label(root, bg="Khaki", text="").pack()

tk.Button(root, text="Binarium", command = fr1).pack()
tk.Button(root, text="Security codes", command =fr2).pack()
tk.Button(root, text="Password generator", command =fr3).pack()

tk.Label(root, background="Khaki", text="").pack()

tk.Button(root, text="?",command=help).pack()
tk.Button(root, text="contacto",command=reference).pack()
tk.Label(root, bg="Khaki", text="").pack()
tk.Button(root, text="quit", command = root.destroy).pack()

root.mainloop()