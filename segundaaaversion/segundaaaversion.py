import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

# -------------------------------------------------------
# CONFIG / VENTANA PRINCIPAL
# -------------------------------------------------------
ventana = tk.Tk()
ventana.title("Reventa de Maquillaje")

ANCHO, ALTO = 900, 700
pant_ancho = ventana.winfo_screenwidth()
pant_alto = ventana.winfo_screenheight()
x = (pant_ancho // 2) - (ANCHO // 2)
y = (pant_alto // 2) - (ALTO // 2)
ventana.geometry(f"{ANCHO}x{ALTO}+{x}+{y}")
ventana.configure(bg="white")

# -------------------------------------------------------
# COLORES / ESTILO
# -------------------------------------------------------
COLOR_FONDO = "#ffffff"
COLOR_PANEL = "#102542"
COLOR_AZUL = "#0A1A2F"
COLOR_BARRA_SUP = "#f7d4e7"
COLOR_BOTON = "#0a2b45"
FUENTE_TITULO = ("Arial", 14, "bold")
ROSA = COLOR_BARRA_SUP
CELESTE = "#e8f6ff"

# -------------------------------------------------------
# Estado global de usuario (válido sólo mientras la app corre)
# -------------------------------------------------------
current_username = "kim"   # credenciales iniciales (por defecto)
current_password = "123"

# Referencias a widgets que actualizaremos en tiempo real
lbl_panel_title = None
lbl_menu_welcome = None
lbl_header_title = None

# -------------------------------------------------------
# UTIL: carga segura de imágenes
# -------------------------------------------------------
def cargar_imagen(path, w, h):
    """Intenta cargar y redimensionar una imagen; devuelve PhotoImage o None."""
    try:
        if not os.path.exists(path):
            return None
        img = Image.open(path)
        img = img.resize((w, h))
        return ImageTk.PhotoImage(img)
    except Exception:
        return None

# -------------------------------------------------------
# ARREGLO DE PRODUCTOS
# -------------------------------------------------------
carrito = []
productos = [
    ["Polvo matificante", "Pink Up", "115"],
    ["Gloss", "Italia Deluxe", "60"],
    ["Delineador de ojos", "Prosa", "37"],
    ["Labial", "Pink Up", "49"],
    ["Rizador de pestañas", "Princessa", "36"],
    ["Polvo traslúcido", "Pink Up", "110"],
    ["Labial semi mate", "Italia Deluxe", "48"],
    ["Aceite para pestañas", "Prosa", "60"]
]

# -------------------------------------------------------
# BARRA SUPERIOR (para compatibilidad con tu código original)
# -------------------------------------------------------
barra_superior = tk.Frame(ventana, bg=COLOR_BARRA_SUP, height=56)
barra_superior.pack(fill="x")

# --- NUEVO: Botón de Hamburguesa ---
# Se crea el botón de hamburguesa y se gestiona la visibilidad del panel lateral
panel_visible = tk.BooleanVar(value=True)

def toggle_panel_lateral():
    """Alterna la visibilidad del panel lateral."""
    if panel_visible.get():
        panel_lateral.pack_forget()
        contenedor_derecho.pack(side="left", fill="both", expand=True) # expandir a todo
        panel_visible.set(False)
    else:
        contenedor_derecho.pack_forget() # desempaquetar el derecho para reordenar
        panel_lateral.pack(side="left", fill="y")
        contenedor_derecho.pack(side="right", fill="both", expand=True)
        panel_visible.set(True)

btn_hamburguesa = tk.Button(barra_superior, text="☰", font=("Arial", 16, "bold"),
                           bg=COLOR_BARRA_SUP, relief="flat", command=toggle_panel_lateral)
btn_hamburguesa.pack(side="left", padx=8)
# -----------------------------------

tk.Label(barra_superior, text="Fresita Makeup - Panel", bg=COLOR_BARRA_SUP,
         font=("Arial", 14, "bold")).pack(side="left", padx=8)

# -------------------------------------------------------
# LAYOUT: Panel lateral + contenedor derecho
# -------------------------------------------------------
panel_lateral = tk.Frame(ventana, bg=COLOR_PANEL, width=200)
panel_lateral.pack(side="left", fill="y")

contenedor_derecho = tk.Frame(ventana, bg=COLOR_FONDO)
contenedor_derecho.pack(side="right", fill="both", expand=True) # Inicialmente a la derecha

# -------------------------------------------------------
# Función: crear encabezado y pie (fijo, visible en todas las páginas)
# -------------------------------------------------------
def crear_encabezado_y_pie(parent):
    """
    Crea un encabezado y pie en el 'parent' (contenedor_derecho).
    Debe llamarse una sola vez; los frames permanecerán visibles.
    """
    global lbl_header_title
    # Header
    header = tk.Frame(parent, bg=ROSA, height=80)
    header.pack(fill="x")
    header.pack_propagate(False)  # mantener altura fija

    cont = tk.Frame(header, bg=ROSA)
    cont.pack(pady=5, fill="x", padx=10)

    logo = cargar_imagen("logo.png", 60, 60)
    if logo:
        lbl_logo = tk.Label(cont, image=logo, bg=ROSA)
        lbl_logo.image = logo
        lbl_logo.pack(side="left", padx=10)
    else:
        tk.Label(cont, text="🍓", font=("Arial", 24), bg=ROSA).pack(side="left", padx=10)

    textos = tk.Frame(cont, bg=ROSA)
    textos.pack(side="left")
    lbl_header_title = tk.Label(textos, text="Fresita Makeup", font=("Arial", 18, "bold"), bg=ROSA)
    lbl_header_title.pack(anchor="w")
    tk.Label(textos, text="Belleza dulce como una fresa.", font=("Arial", 9), bg=ROSA).pack(anchor="w")

    # Footer
    footer = tk.Frame(parent, bg=ROSA, height=56)
    footer.pack(side="bottom", fill="x")
    footer.pack_propagate(False)

    left = tk.Frame(footer, bg=ROSA)
    left.pack(side="left", fill="y", padx=8)
    tk.Label(left, text="© 2025 Fresita Makeup - Todos los derechos reservados", bg=ROSA).pack(side="left", padx=6)

    # redes (si existen)
    redes = tk.Frame(footer, bg=ROSA)
    redes.pack(side="right", padx=10)
    face = cargar_imagen("Face.png", 25, 25)
    ins = cargar_imagen("Inst.png", 25, 25)
    ximg = cargar_imagen("whats.png", 25, 25)
    if face:
        lbl_face = tk.Label(redes, image=face, bg=ROSA, cursor="hand2")
        lbl_face.image = face
        lbl_face.pack(side="left", padx=5)
    if ins:
        lbl_ins = tk.Label(redes, image=ins, bg=ROSA, cursor="hand2")
        lbl_ins.image = ins
        lbl_ins.pack(side="left", padx=5)
    if ximg:
        lbl_x = tk.Label(redes, image=ximg, bg=ROSA, cursor="hand2")
        lbl_x.image = ximg
        lbl_x.pack(side="left", padx=5)

# Llamamos para crear header/footer (aparecerán en todas las páginas del contenedor derecho)
crear_encabezado_y_pie(contenedor_derecho)

# -------------------------------------------------------
# Dentro del contenedor derecho mantenemos tu scroll y frame_principal
# -------------------------------------------------------
contenedor_scroll = tk.Frame(contenedor_derecho, bg=COLOR_FONDO)
contenedor_scroll.pack(fill="both", expand=True, padx=10, pady=(6,6))

canvas = tk.Canvas(contenedor_scroll, bg="white")
canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(contenedor_scroll, orient="vertical", command=canvas.yview)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)
canvas.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

frame_principal = tk.Frame(canvas, bg="white")
canvas.create_window((0, 0), window=frame_principal, anchor="nw")

# -------------------------------------------------------
# PANEL LATERAL: botones y label (estilo fijo)
# -------------------------------------------------------
lbl_panel_title = tk.Label(panel_lateral, text=f"🍓 {current_username.upper()}", font=("Arial", 18, "bold"),
         bg=COLOR_PANEL, fg="white")
lbl_panel_title.pack(pady=(16, 8))

# Guardamos botones para poder activarlos/desactivarlos
panel_buttons = {}

def crear_btn_panel(texto, comando):
    btn = tk.Button(panel_lateral, text=texto, width=18, bg=COLOR_AZUL, fg="white",
              relief="flat", font=("Arial", 11), command=comando)
    btn.pack(pady=8, padx=10)
    panel_buttons[texto] = btn
    return btn

# -------------------------------------------------------
# FRAMES INTERNOS
# -------------------------------------------------------
frame_inicio = tk.Frame(frame_principal, bg="white")
frame_login = tk.Frame(frame_principal, bg="white")
frame_menu_login = tk.Frame(frame_principal, bg="white")
frame_info = tk.Frame(frame_principal, bg="white")
frame_contacto = tk.Frame(frame_principal, bg="white")
frame_catalogo = tk.Frame(frame_principal, bg="white")
frame_compras = tk.Frame(frame_principal, bg="white")
frame_historial = tk.Frame(frame_principal, bg="white")
frame_soporte = tk.Frame(frame_principal, bg="white")
frame_recuperar = tk.Frame(frame_principal, bg="white")
# Nuevo: frame para el formulario de contacto (integrado)
frame_formulario = tk.Frame(frame_principal, bg="white")
# Nuevo: frame perfil de usuario
frame_perfil = tk.Frame(frame_principal, bg="white")


def limpiar_frames():
    frame_inicio.pack_forget()
    frame_login.pack_forget()
    frame_menu_login.pack_forget()
    frame_info.pack_forget()
    frame_contacto.pack_forget()
    frame_catalogo.pack_forget()
    frame_compras.pack_forget()
    frame_historial.pack_forget()
    frame_soporte.pack_forget()
    frame_recuperar.pack_forget()
    frame_formulario.pack_forget()
    frame_perfil.pack_forget()

# Navegación (mantener nombres)
def mostrar_login():
    limpiar_frames()
    frame_login.pack(fill="both", expand=True)

def mostrar_menu_login():
    limpiar_frames()
    frame_menu_login.pack(fill="both", expand=True)

def abrir_info():
    limpiar_frames()
    frame_info.pack(fill="both", expand=True)

def abrir_contacto():
    limpiar_frames()
    frame_contacto.pack(fill="both", expand=True)

def abrir_catalogo():
    limpiar_frames()
    frame_catalogo.pack(fill="both", expand=True)
    actualizar_catalogo()

def abrir_compras():
    limpiar_frames()
    frame_compras.pack(fill="both", expand=True)
    actualizar_compras()

def abrir_historial():
    limpiar_frames()
    frame_historial.pack(fill="both", expand=True)

def abrir_soporte():
    limpiar_frames()
    frame_soporte.pack(fill="both", expand=True)

def cerrar_aplicacion():
    ventana.destroy()

# -------------------------------------------------------
# FORMULARIO DE CONTACTO (ahora como frame integrado)
# -------------------------------------------------------
tk.Label(frame_formulario, text="Formulario de contacto", bg="white", font=("Arial", 16)).pack(pady=(12,6))

tk.Label(frame_formulario, text="Correo electrónico:", bg="white", anchor="w").pack(fill="x", padx=12, pady=(6,2))
entrada_email_form = tk.Entry(frame_formulario, width=50)
entrada_email_form.pack(padx=12)

tk.Label(frame_formulario, text="Comentario:", bg="white", anchor="w").pack(fill="x", padx=12, pady=(10,2))
texto_comentario_form = tk.Text(frame_formulario, width=60, height=10)
texto_comentario_form.pack(padx=12, pady=(0,8))

def enviar_contacto_desde_frame():
    email = entrada_email_form.get().strip()
    comentario = texto_comentario_form.get("1.0", tk.END).strip()
    if not email:
        messagebox.showwarning("Falta correo", "Por favor ingresa tu correo electrónico.")
        return
    # validación simple del formato
    if "@" not in email or "." not in email:
        if not messagebox.askyesno("Correo sin formato", "El correo parece no tener formato correcto. ¿Deseas enviar de todas formas?"):
            return
    if not comentario:
        messagebox.showwarning("Falta comentario", "Por favor escribe un comentario antes de enviar.")
        return

    # Confirmación (aquí podrías guardar o enviar a backend)
    messagebox.showinfo("Enviado", "Gracias — tu mensaje ha sido enviado correctamente.")
    # limpiar formulario o volver al menú
    entrada_email_form.delete(0, tk.END)
    texto_comentario_form.delete("1.0", tk.END)
    mostrar_menu_login()  # opcional: volver al menú de usuario

# --- NUEVO: Botón de Enviar en Formulario ---
tk.Button(frame_formulario, text="Enviar Mensaje", width=20, bg="#2ecc71", fg="white",
          command=enviar_contacto_desde_frame).pack(pady=10)
# -------------------------------------------

def abrir_formulario():
    limpiar_frames()
    frame_formulario.pack(fill="both", expand=True)
    try:
        canvas.configure(scrollregion=canvas.bbox("all"))
    except Exception:
        pass

# -------------------------------------------------------
# ACTIVAR / DESACTIVAR MENU (simples, para evitar errores)
# -------------------------------------------------------
def activar_menu():
    """Habilita todos los botones del panel lateral (simulación de login)."""
    for name, btn in panel_buttons.items():
        btn.configure(state="normal")

def desactivar_menu():
    """Deshabilita botones excepto Inicio y Login (estado inicial)."""
    for name, btn in panel_buttons.items():
        if name in ("🏠 Inicio", "🔐 Login"):
            btn.configure(state="normal")
        else:
            btn.configure(state="disabled")

# aplicar estado inicial
# (los botones serán creados justo debajo y luego se aplicará el estado)

# -------------------------------------------------------
# ====== PÁGINA DE INICIO
# -------------------------------------------------------
try:
    img = Image.open("logo.png")
    img = img.resize((250, 250))
    imagen_inicio = ImageTk.PhotoImage(img)

    label_imagen = tk.Label(frame_inicio, image=imagen_inicio, bg="white")
    label_imagen.image = imagen_inicio
    label_imagen.pack(pady=10)

except Exception:
    tk.Label(frame_inicio, text="[FALTA IMAGEN logo.png]", bg="red", fg="white").pack(pady=10)

lbl_titulo_inicio = tk.Label(frame_inicio, text="Bienvenido a Fresita Makeup", bg="white",
         font=("Arial", 22))
lbl_titulo_inicio.pack(pady=10)

lbl_mision_inicio = tk.Label(frame_inicio, text="Nuestra misión: ofrecer maquillaje accesible, de calidad y tendencia, brindando una experiencia confiable y creativa.",
         bg="white", wraplength=600, justify="center")
lbl_mision_inicio.pack(pady=5)

lbl_vision_inicio = tk.Label(frame_inicio, text="Nuestra visión: ser un emprendimiento juvenil sólido e inspirador que motive a otros jóvenes a perseguir sus sueños.",
         bg="white", wraplength=600, justify="center")
lbl_vision_inicio.pack(pady=5)

lbl_contacto_inicio = tk.Label(frame_inicio, text="Contacto: contacto@fresitamakeup.com", bg="white")
lbl_contacto_inicio.pack(pady=5)
label_ubicacion_inicio = tk.Label(frame_inicio, text="Ubicación: CBT-260", bg="white")
label_ubicacion_inicio.pack(pady=5)

tk.Button(frame_inicio, text="Continuar", width=20,
           command=mostrar_login).pack(pady=20)

# -------------------------------------------------------
# ====== LOGIN
# -------------------------------------------------------
tk.Label(frame_login, text="Iniciar Sesión", bg="white",
         font=("Arial", 18)).pack(pady=(20,10))

lbl_usuario = tk.Label(frame_login, text="Usuario:", bg="white")
lbl_usuario.pack()
entrada_usuario = tk.Entry(frame_login, width=40)
entrada_usuario.pack(pady=4)

lbl_contra = tk.Label(frame_login, text="Contraseña:", bg="white")
lbl_contra.pack()
entrada_contra = tk.Entry(frame_login, width=40, show="*")
entrada_contra.pack(pady=4)


def boton_login_tradicional():
    global current_username, current_password
    usuario = entrada_usuario.get().strip()
    contra = entrada_contra.get().strip()
    if usuario == current_username and contra == current_password:
        # Sincronizar el nombre de usuario global con la entrada de login
        if current_username != usuario:
            current_username = usuario
            name_var.set(usuario)
        
        activar_menu()
        mostrar_menu_login()
    else:
        messagebox.showerror("Error de inicio de sesión", "Usuario o contraseña incorrectos.")


tk.Button(frame_login, text="Iniciar sesión", width=20, command=boton_login_tradicional).pack(pady=8)

tk.Label(frame_login, text="—  Iniciar sesión con redes sociales  —", bg="white").pack(pady=10)


def boton_login_social(provider):
    activar_menu()
    mostrar_menu_login()

tk.Button(frame_login, text="Iniciar sesión con Google", width=30,
           command=lambda: boton_login_social("Google")).pack(pady=6)

tk.Button(frame_login, text="Iniciar sesión con Facebook", width=30,
           command=lambda: boton_login_social("Facebook")).pack(pady=6)

tk.Button(frame_login, text="¿Olvidaste tu contraseña?", fg="blue", bg="white",
           command=lambda: mostrar_recuperar()).pack(pady=14)

mensaje_error_login = tk.Label(frame_login, text="", fg="red", bg="white")
mensaje_error_login.pack()

# RECUPERAR CONTRASEÑA (sin uso)
tk.Label(frame_recuperar, text="Recuperar contraseña", bg="white",
         font=("Arial", 18)).pack(pady=(20,10))
tk.Label(frame_recuperar, text="Nuevo usuario:", bg="white").pack()
entrada_usuario_nuevo = tk.Entry(frame_recuperar, width=40)
entrada_usuario_nuevo.pack(pady=4)
tk.Label(frame_recuperar, text="Nueva contraseña:", bg="white").pack()
entrada_contra_nueva = tk.Entry(frame_recuperar, width=40, show="*")
entrada_contra_nueva.pack(pady=4)


def mostrar_recuperar():
    limpiar_frames()
    frame_recuperar.pack(fill="both", expand=True)


def guardar_nueva_contraseña():
    global current_username, current_password
    nuevo_usuario = entrada_usuario_nuevo.get().strip()
    nueva_contra = entrada_contra_nueva.get().strip()
    
    # Actualiza las credenciales globales
    current_username = nuevo_usuario
    current_password = nueva_contra
    
    # Sincroniza con las variables de perfil (aunque no es estrictamente necesario, es buena práctica)
    name_var.set(nuevo_usuario)
    pass_var.set(nueva_contra)


    entrada_usuario.delete(0, tk.END)
    entrada_contra.delete(0, tk.END)

    entrada_usuario.insert(0, nuevo_usuario)
    entrada_contra.insert(0, nueva_contra)

    messagebox.showinfo("Éxito", "La contraseña fue actualizada correctamente.")
    mostrar_login()

tk.Button(frame_recuperar, text="Guardar", width=20, command=guardar_nueva_contraseña).pack(pady=10)
tk.Button(frame_recuperar, text="Volver", width=12, command=mostrar_login).pack(pady=6)

# -------------------------------------------------------
# FRAME_MENU_LOGIN
# -------------------------------------------------------
lbl_menu_welcome = tk.Label(frame_menu_login, text=f"Bienvenido a {current_username}", bg="white", font=("Arial", 20))
lbl_menu_welcome.pack(pady=18)

# Los botones del menú de usuario
btn_info_local = tk.Button(frame_menu_login, text="Información", width=20, command=abrir_info)
btn_info_local.pack(pady=6)
btn_contacto_local = tk.Button(frame_menu_login, text="Contacto", width=20, command=abrir_contacto)
btn_contacto_local.pack(pady=6)
btn_cerrar_sesion_local = tk.Button(frame_menu_login, text="Cerrar sesión", width=20, command=lambda: (desactivar_menu(), mostrar_login()))
btn_cerrar_sesion_local.pack(pady=12)

# -------------------------------------------------------
# FRAME_INFO Y CONTACTO (MANTENIDOS)
# -------------------------------------------------------
tk.Label(frame_info, text="Información de la empresa", bg="white", font=("Arial", 16)).pack(pady=18)

tk.Label(frame_info,
          text="Nuestra misión: ofrecer maquillaje accesible, de calidad y tendencia, "
               "brindando una experiencia confiable y creativa.",
          bg="white", wraplength=600, justify="left").pack(pady=10)

tk.Label(frame_info,
          text="Nuestra visión: ser un emprendimiento juvenil sólido e inspirador que motive "
               "a otros jóvenes a perseguir sus sueños.",
          bg="white", wraplength=600, justify="left").pack(pady=10)

tk.Button(frame_info, text="Volver", command=mostrar_menu_login).pack(pady=10)

tk.Label(frame_contacto, text="Contacto de la empresa", bg="white", font=("Arial", 16)).pack(pady=8)

tk.Label(
    frame_contacto,
    text="Dirección: CBT-260\n"
         "Teléfono: 2212-7860-00\n"
         "Correo electrónico: contacto@fresitamakeup.com\n"
         "Código postal: 72480",
    bg="white", justify="left"
).pack(pady=6)

tk.Button(frame_contacto, text="Volver", command=mostrar_menu_login).pack(pady=10)

# ------------------------------------------------------- 
# CATALOGO
# -------------------------------------------------------
tk.Label(frame_catalogo, text="Catálogo de productos", bg="white", font=("Arial", 18)).pack(pady=14)

contenedor_catalogo = tk.Frame(frame_catalogo, bg="white")
contenedor_catalogo.pack(fill="both", expand=True, padx=20, pady=(0,20))

def agregar_carrito(ind):
    if 0 <= ind < len(productos):
        producto_a_agregar = productos[ind]
        carrito.append(producto_a_agregar)
        messagebox.showinfo("Agregado", f"{producto_a_agregar[0]} fue agregado al carrito.")
        abrir_compras()
    else:
        messagebox.showerror("Error", "Índice de producto no válido.")


def crear_tarjeta(i):
    if i >= len(productos):
        return

    nombre = productos[i][0]
    marca = productos[i][1]
    precio = productos[i][2]

    tarjeta = tk.Frame(contenedor_catalogo, bd=1, relief="ridge", padx=12, pady=10, bg="#fff7fb")
    tarjeta.pack(fill="x", pady=8)

    tk.Label(tarjeta, text=f"Producto: {nombre}", anchor="w", bg="#fff7fb",
              font=("Arial", 12, "bold")).pack(anchor="w")
    tk.Label(tarjeta, text=f"Marca: {marca}", anchor="w", bg="#fff7fb").pack(anchor="w")
    tk.Label(tarjeta, text=f"Precio: ${precio}", anchor="w", bg="#fff7fb").pack(anchor="w")

    btn_agregar = tk.Button(tarjeta, text="+ Agregar", bg="#c0392b", fg="white",
                             width=10, command=lambda ind=i: agregar_carrito(ind))
    btn_agregar.pack(anchor="e", pady=6)

    crear_tarjeta(i + 1)

def actualizar_catalogo():
    childs = contenedor_catalogo.winfo_children()
    while len(childs) > 0:
        childs[0].destroy()
        childs = contenedor_catalogo.winfo_children()
    crear_tarjeta(0)

tk.Button(frame_catalogo, text="Volver", command=mostrar_menu_login).pack(pady=8)

# -------------------------------------------------------
# COMPRAS / HISTORIAL / SOPORTE
# -------------------------------------------------------
contenedor_compras_lista = tk.Frame(frame_compras, bg="white")

def eliminar_producto(index):
    if 0 <= index < len(carrito):
        nombre_eliminado = carrito[index][0]
        del carrito[index]
        messagebox.showinfo("Eliminado", f"El producto {nombre_eliminado} fue eliminado del carrito.")
        actualizar_compras()
    else:
        messagebox.showerror("Error", "Índice de eliminación no válido.")


def actualizar_compras():
    for widget in contenedor_compras_lista.winfo_children():
        widget.destroy()

    if not carrito:
        tk.Label(contenedor_compras_lista, text="Tu carrito de compras está vacío.",
                 bg="white", font=("Arial", 12)).pack(pady=20)
        return

    total_acumulado = 0.0

    for i, producto in enumerate(carrito):
        nombre, marca, precio_str = producto
        # Manejo de excepción en caso de que precio_str no sea un número
        try:
            precio = float(precio_str)
        except ValueError:
            precio = 0.0 # O el manejo de error que prefieras
        total_acumulado += precio

        tarjeta_compra = tk.Frame(contenedor_compras_lista, bd=1, relief="groove", padx=10, pady=6, bg="#e0f7fa")
        tarjeta_compra.pack(fill="x", pady=5)

        tk.Label(tarjeta_compra, text=f"{nombre} ({marca}) - ${precio_str}", anchor="w",
                 bg="#e0f7fa", font=("Arial", 11)).pack(side="left", padx=5)

        # CORREGIDO: el comando ahora llama a la función correcta 'eliminar_producto'
        btn_eliminar = tk.Button(tarjeta_compra, text="Eliminar", bg="#95a5a6", fg="white",
                                 command=lambda index=i: eliminar_producto(index))
        btn_eliminar.pack(side="right", padx=5)

    tk.Label(contenedor_compras_lista, text="---", bg="white").pack(fill="x", pady=5)
    tk.Label(contenedor_compras_lista, text=f"Total: ${total_acumulado:.2f}",
             bg="white", font=("Arial", 14, "bold"), fg="#2ecc71").pack(pady=(0, 10))

tk.Label(frame_compras, text="🛍️ Proceso de Compra", bg="white", font=("Arial", 16)).pack(pady=14)
contenedor_compras_lista.pack(fill="both", expand=True, padx=20)
tk.Button(frame_compras, text="Finalizar Compra", width=20, bg="#2ecc71", fg="white").pack(pady=10)
tk.Button(frame_compras, text="Volver al Menú", command=mostrar_menu_login).pack(pady=8)

tk.Label(frame_historial, text="Historial", bg="white", font=("Arial", 16)).pack(pady=14)
tk.Button(frame_historial, text="Volver", command=mostrar_menu_login).pack(pady=8)

tk.Label(frame_soporte, text="Soporte", bg="white", font=("Arial", 16)).pack(pady=14)
tk.Button(frame_soporte, text="Volver", command=mostrar_menu_login).pack(pady=8)

# -------------------------------------------------------
# PERFIL DE USUARIO (nuevo)
# -------------------------------------------------------
# Variables vinculadas para cambio en tiempo real
name_var = tk.StringVar(value=current_username)
pass_var = tk.StringVar(value=current_password)

tk.Label(frame_perfil, text="Perfil de usuario", bg="white", font=("Arial", 16)).pack(pady=12)

tk.Label(frame_perfil, text="Nombre de usuario:", bg="white").pack(anchor="w", padx=12)
entrada_nombre_perfil = tk.Entry(frame_perfil, textvariable=name_var, width=40)
entrada_nombre_perfil.pack(padx=12, pady=6)

tk.Label(frame_perfil, text="Contraseña:", bg="white").pack(anchor="w", padx=12)
entrada_contra_perfil = tk.Entry(frame_perfil, textvariable=pass_var, width=40, show="*")
entrada_contra_perfil.pack(padx=12, pady=6)

# Comentario: los cambios se aplican en tiempo real mientras se escribe

def _on_name_change(*args):
    global current_username
    # Solo actualiza si no está vacío o solo espacios
    temp_user = name_var.get().strip()
    if temp_user:
        current_username = temp_user
        # actualizar widgets visibles
        if lbl_panel_title:
            lbl_panel_title.config(text=f"🍓 {current_username.upper()}")
        if lbl_menu_welcome:
            lbl_menu_welcome.config(text=f"Bienvenido a {current_username}")
        # sincronizar con campo de login
        entrada_usuario.delete(0, tk.END)
        entrada_usuario.insert(0, current_username)
    
def _on_pass_change(*args):
    global current_password
    current_password = pass_var.get()
    # sincronizar con campo de login
    entrada_contra.delete(0, tk.END)
    entrada_contra.insert(0, current_password)

# Se inicializa el rastreo después de crear todos los widgets involucrados
name_var.trace_add("write", _on_name_change)
pass_var.trace_add("write", _on_pass_change)

# Botones
tk.Button(frame_perfil, text="Volver", width=12, command=mostrar_menu_login).pack(pady=12)

# Función para abrir el perfil
def abrir_perfil():
    limpiar_frames()
    frame_perfil.pack(fill="both", expand=True)
    # Sincronizar al abrir, por si el login cambió el valor
    name_var.set(current_username)
    pass_var.set(current_password)
    try:
        canvas.configure(scrollregion=canvas.bbox("all"))
    except Exception:
        pass

# -------------------------------------------------------
# Crear botones del panel lateral (orden solicitado)
# -------------------------------------------------------
# Limpiamos cualquier botón previo (si existiera)
for b in list(panel_buttons.keys()):
    w = panel_buttons.pop(b)
    try:
        w.destroy()
    except Exception:
        pass

crear_btn_panel("🏠 Inicio", lambda: (limpiar_frames(), frame_inicio.pack(fill="both", expand=True)))
crear_btn_panel("🔐 Login", lambda: mostrar_login())
crear_btn_panel("📩 Formulario de contacto", abrir_formulario)
crear_btn_panel("👤 Perfil de usuario", abrir_perfil)
# resto de botones a criterio
crear_btn_panel("🛍️ Catálogo", lambda: abrir_catalogo())
crear_btn_panel("🧾 Compras", lambda: abrir_compras())
crear_btn_panel("📜 Historial", lambda: abrir_historial())
crear_btn_panel("📨 Soporte", lambda: abrir_soporte())
crear_btn_panel("ℹ️ Información", lambda: abrir_info())
crear_btn_panel("📞 Contacto", lambda: abrir_contacto())
crear_btn_panel("⬅ Cerrar app", lambda: cerrar_aplicacion())

# aplicar estado inicial después de crear botones
desactivar_menu()

# -------------------------------------------------------
# Inicio: mostrar pantalla de inicio
# -------------------------------------------------------
limpiar_frames()
frame_inicio.pack(fill="both", expand=True)

ventana.mainloop()