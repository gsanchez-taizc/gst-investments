import os
import time
from datetime import datetime, time, timedelta
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import tkinter as tk

# Crear la ventana principal
window = tk.Tk()
window.title("Plataforma de inversiones bursátiles")
window.geometry("700x400")
window.config(bg="#F4F4F4")  # Fondo neutro claro


# Colores modernos
PRIMARY_COLOR = "#1D3557"
ACCENT_COLOR = "#E63946"
TEXT_COLOR = "#F1FAEE"
BG_COLOR = "#A8DADC"

# -------- Variables de perfil de trading --------
saldo_inicial = 100000.0
saldo_actual = saldo_inicial
portafolio = {}  # {ticker: {"cantidad": x, "precio_promedio": y}}
historial_operaciones = []
ganancias_realizadas = 0.0  


def mostrar_frame(frame):
    frame.tkraise()


# Contenedor que apila los frames
container = tk.Frame(window)
container.pack(fill="both", expand=True)


# Crear todos los frames
frames = {}
for name in ["main", "recomendaciones", "survey", "survey2", "resumen", "recomendaciones_finales", "detalles_acciones","frame_datos_ticker" ]:
    frames[name] = tk.Frame(container, bg=BG_COLOR, width=700, height=400)
    frames[name].place(relwidth=1, relheight=1)
frames["datos_ticker"] = tk.Frame(container, bg=BG_COLOR, width=700, height=400)
frames["datos_ticker"].place(relwidth=1, relheight=1)

# -------- Variables de preguntas --------
q1_var = tk.StringVar(value="Media")
q2_var = tk.StringVar(value="1-3 años")
q3_var = tk.StringVar(value="Media")
q4_vars = [tk.BooleanVar() for _ in range(5)]
q5_var = tk.StringVar(value="Media")
q6_var = tk.StringVar(value="No")


# -------- Contenido del main_frame --------
main_content = tk.Frame(frames["main"], bg=BG_COLOR)
main_content.place(relx=0.5, rely=0.5, anchor="center")

frame_datos_ticker = tk.Frame(window)

title_label = tk.Label(main_content, text="Desarrolla tu experiencia en las inversiones con nuestro programa",
    font=("Segoe UI", 26, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR)
title_label.pack(pady=(0, 30))


botones_frame = tk.Frame(main_content, bg=BG_COLOR)
botones_frame.pack()


tk.Button(botones_frame, text="Recomendaciones de Operaciones",
    command=lambda: mostrar_frame(frames["recomendaciones"]),
    font=("Segoe UI", 14), bg=ACCENT_COLOR, fg=TEXT_COLOR, padx=20, pady=10, relief="flat").pack(side="left", padx=10)

tk.Button(botones_frame, text="Simulador de Day Trading",
    command=lambda: mostrar_frame(frames["simulador"]),
    font=("Segoe UI", 14), bg=ACCENT_COLOR, fg=TEXT_COLOR, padx=20, pady=10, relief="flat").pack(side="left", padx=10)


# -------- recomendaciones_frame --------
tk.Button(frames["recomendaciones"], text="← Volver",
    command=lambda: mostrar_frame(frames["main"]),
    font=("Segoe UI", 12, "bold"), bg=PRIMARY_COLOR, fg=TEXT_COLOR, relief="flat", padx=12, pady=6).place(x=10, y=10)


reco_content = tk.Frame(frames["recomendaciones"], bg=BG_COLOR)
reco_content.place(relx=0.5, rely=0.5, anchor="center")


tk.Label(reco_content, text="Recomendación de operaciones bursátiles",
    font=("Segoe UI", 24, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR).pack(pady=(10, 20))


tk.Label(reco_content, text="Aquí podrás recibir recomendaciones basadas en análisis de datos bursátiles en tiempo real.",
    font=("Segoe UI", 16), bg=BG_COLOR, fg="black", wraplength=600, justify="center").pack(pady=(0, 30))


tk.Button(reco_content, text="Comenzar análisis",
    command=lambda: mostrar_frame(frames["survey"]),
    font=("Segoe UI", 16), bg=ACCENT_COLOR, fg=TEXT_COLOR, padx=24, pady=12, relief="flat").pack()


# -------- survey_frame --------
tk.Button(frames["survey"], text="← Volver",
    command=lambda: mostrar_frame(frames["recomendaciones"]),
    font=("Segoe UI", 12, "bold"), bg=PRIMARY_COLOR, fg=TEXT_COLOR, relief="flat", padx=12, pady=6).place(x=10, y=10)


survey_content = tk.Frame(frames["survey"], bg=BG_COLOR)
survey_content.place(relx=0.5, rely=0.5, anchor="center")


tk.Label(survey_content, text="Construye tu perfil de inversor",
    font=("Segoe UI", 24, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR).pack(pady=(0, 20))


tk.Label(survey_content, text="1. ¿Qué nivel de riesgo tolerarías en tus operaciones?",
    font=("Segoe UI", 16, "bold"), bg=BG_COLOR).pack(anchor="w")


for opt in ["Bajo", "Medio", "Alto"]:
    tk.Radiobutton(survey_content, text=opt, variable=q1_var, value=opt,
                   font=("Segoe UI", 14), bg=BG_COLOR).pack(anchor="w")


tk.Label(survey_content, text="2. ¿Qué horizonte temporal desearías para tus inversiones?",
    font=("Segoe UI", 16, "bold"), bg=BG_COLOR).pack(anchor="w", pady=(10, 0))


for opt in ["1 mes", "6 mes", "1 año", "1-3 años", "3-5 años", "> 5 años"]:
    tk.Radiobutton(survey_content, text=opt, variable=q2_var, value=opt,
                   font=("Segoe UI", 14), bg=BG_COLOR).pack(anchor="w")


tk.Label(survey_content, text="3. ¿Cuál es tu experiencia previa en inversiones?",
    font=("Segoe UI", 16, "bold"), bg=BG_COLOR).pack(anchor="w", pady=(10, 0))


for opt in ["Nula", "Básica", "Media", "Alta"]:
    tk.Radiobutton(survey_content, text=opt, variable=q3_var, value=opt,
                   font=("Segoe UI", 14), bg=BG_COLOR).pack(anchor="w")


tk.Button(survey_content, text="Siguiente",
    command=lambda: mostrar_frame(frames["survey2"]),
    font=("Segoe UI", 16), bg=ACCENT_COLOR, fg=TEXT_COLOR, padx=20, pady=10, relief="flat").pack(pady=30)


# -------- survey2_frame --------
tk.Button(frames["survey2"], text="← Volver",
    command=lambda: mostrar_frame(frames["survey"]),
    font=("Segoe UI", 12, "bold"), bg=PRIMARY_COLOR, fg=TEXT_COLOR, relief="flat", padx=12, pady=6).place(x=10, y=10)


survey2_content = tk.Frame(frames["survey2"], bg=BG_COLOR)
survey2_content.place(relx=0.5, rely=0.5, anchor="center")


tk.Label(survey2_content, text="Construye tu perfil de inversor",
    font=("Segoe UI", 24, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR).pack(pady=(0, 20))


tk.Label(survey2_content, text="4. ¿En qué sector/es te gustaría operar?",
    font=("Segoe UI", 16, "bold"), bg=BG_COLOR).pack(anchor="w", pady=(10, 0))


sectores = ["Tecnología", "Energía", "Salud", "Finanzas", "Industria y materiales"]
for i, sector in enumerate(sectores):
    tk.Checkbutton(survey2_content, text=sector, variable=q4_vars[i],
                   font=("Segoe UI", 14), bg=BG_COLOR).pack(anchor="w")


tk.Label(survey2_content, text="5. ¿A qué nivel de volatilidad desearías afrontarte?",
    font=("Segoe UI", 16, "bold"), bg=BG_COLOR).pack(anchor="w", pady=(10, 0))


for opt in ["Alta", "Media", "Baja"]:
    tk.Radiobutton(survey2_content, text=opt, variable=q5_var, value=opt,
                   font=("Segoe UI", 14), bg=BG_COLOR).pack(anchor="w")


tk.Button(survey2_content, text="Confirmar",
    command=lambda: actualizar_resumen(),
    font=("Segoe UI", 16), bg=ACCENT_COLOR, fg=TEXT_COLOR, padx=24, pady=12, relief="flat").pack(pady=30)


# -------- resumen_frame --------
tk.Button(frames["resumen"], text="← Volver",
    command=lambda: mostrar_frame(frames["survey2"]),
    font=("Segoe UI", 12, "bold"), bg=PRIMARY_COLOR, fg=TEXT_COLOR, relief="flat", padx=12, pady=6).place(x=10, y=10)


resumen_content = tk.Frame(frames["resumen"], bg=BG_COLOR)
resumen_content.place(relx=0.5, rely=0.5, anchor="center")


resumen_text = tk.Label(resumen_content, text="", justify="left", font=("Segoe UI", 14), bg=BG_COLOR, wraplength=600)
resumen_text.pack(pady=20)


tk.Button(resumen_content, text="Ver resultados",
    command=lambda: mostrar_recomendaciones(),
    font=("Segoe UI", 16), bg=ACCENT_COLOR, fg=TEXT_COLOR, padx=20, pady=10, relief="flat").pack(pady=10)




def actualizar_resumen():
    resumen = f"""
Resumen de tus respuestas:
1. Nivel de riesgo: {q1_var.get()}
2. Horizonte temporal: {q2_var.get()}
3. Experiencia previa: {q3_var.get()}
4. Sectores elegidos: {', '.join([sectores[i] for i, var in enumerate(q4_vars) if var.get()]) or "Ninguno"}
5. Volatilidad deseada: {q5_var.get()}
"""
    resumen_text.config(text=resumen)
    mostrar_frame(frames["resumen"])


   
# ----- BASE DE DATOS DE ACCIONES SIMPLIFICADA -----


import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

# Ruta al archivo JSON de credenciales
cred_path = r"C:\Users\gstca\Downloads\IA_CompSci\stocks-database-gonzalost-firebase-adminsdk-fbsvc-bd2fb87912.json"
cred = credentials.Certificate(cred_path)
firebase_admin.initialize_app(cred)
db = firestore.client()

# IDs de documentos
doc_ids = {
    "Riesgo": "ROcA3jQ5GfQxzA5krQZe",
    "Sector": "tAG2wJCn1Cs3l5bKkGP8",
    "Volatilidad": "HuNao3AAbfnZ9MglcW09"
}

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--log-level=3  ")
chrome_options.add_argument("--disable-extensions")
chrome_options.add_argument("--disable-notifications")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
)
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)



# Función para cargar los datos de Firebase
def cargar_acciones():
    acciones = []

    # leer los documentos
    riesgo_doc = db.collection("Riesgo").document(doc_ids["Riesgo"]).get().to_dict()
    sector_doc = db.collection("Sector").document(doc_ids["Sector"]).get().to_dict()
    volatilidad_doc = db.collection("Volatilidad").document(doc_ids["Volatilidad"]).get().to_dict()

    # recorremos los tickers en riesgo
    for ticker in riesgo_doc.keys():
        accion = {
            "ticker": ticker,
            "nombre": ticker,
            "riesgo": riesgo_doc[ticker],
            "sector": sector_doc.get(ticker, "Desconocido"),
            "volatilidad": volatilidad_doc.get(ticker, "Desconocido"),
          }
        acciones.append(accion)
    return acciones

acciones = cargar_acciones()


def generar_recomendaciones():
    # --- normalizaciones / mapeos ---
    # sectores seleccionados (normalizados)
    sectores_seleccionados = [sectores[i] for i, var in enumerate(q4_vars) if var.get()]
    sectores_sel_norm = [s.strip().lower() for s in sectores_seleccionados]

    # riesgo (mapear y normalizar)
    riesgo_map = {"baja": "bajo", "media": "medio", "alta": "alto"}
    riesgo_usuario_raw = (q1_var.get() or "").strip().lower()
    riesgo_usuario = riesgo_map.get(riesgo_usuario_raw, riesgo_usuario_raw)

    # volatilidad: mapear sinónimos comunes a valores normalizados
    volatilidad_map = {
        "alta": "alta", "high": "alta", "h": "alta",
        "media": "media", "moderada": "media", "m": "media",
        "baja": "baja", "low": "baja", "l": "baja"
    }
    q5_raw = (q5_var.get() or "").strip().lower()
    q5_val = volatilidad_map.get(q5_raw, q5_raw)


    recomendaciones = []
    logs = []  # lista de por qué se descartó cada acción

    for accion in acciones:
        ticker = accion.get("ticker", "<sin ticker>")
        nombre = accion.get("nombre", ticker)

        # Normalizar campos de la base de datos
        sector = (accion.get("sector", "") or "").strip().lower()
        riesgo_acc = (accion.get("riesgo", "") or "").strip().lower()
        volatilidad_acc_raw = str(accion.get("volatilidad", "") or "").strip().lower()
        volatilidad_acc = volatilidad_map.get(volatilidad_acc_raw, volatilidad_acc_raw)

        # comprobaciones
        sector_ok = True if not sectores_sel_norm else (sector in sectores_sel_norm)
        riesgo_ok = (riesgo_acc == riesgo_usuario)
        volatilidad_ok = (volatilidad_acc == q5_val)

        # si cumple todos, añadir
        if sector_ok and riesgo_ok and volatilidad_ok:
            recomendaciones.append(f"- {nombre} ({ticker})")
        else:
            razones = []
            if not sector_ok:
                razones.append(f"sector: '{sector}' no está en {sectores_sel_norm}")
            if not riesgo_ok:
                razones.append(f"riesgo: '{riesgo_acc}' != '{riesgo_usuario}'")
            if not volatilidad_ok:
                razones.append(f"volatilidad: '{volatilidad_acc}' != '{q5_val}'")


    # Resultado
    if not recomendaciones:
        resumen = ["No se encontraron acciones que coincidan exactamente con tu perfil. Intenta ampliar criterios."]
        resumen.append("") 
        resumen.append("Comprobaciones (primeros 30 tickers examinados):")
        resumen.extend(logs[:30])
        resumen.append("")
        resumen.append("Valores buscados:")
        resumen.append(f"- Sectores seleccionados (normalizados): {sectores_sel_norm if sectores_sel_norm else 'ninguno (todos)'}")
        resumen.append(f"- Riesgo buscado: '{riesgo_usuario}'")
        resumen.append(f"- Volatilidad buscada: '{q5_val}'")
        resumen.append(f"- Nº de acciones en BD examinadas: {len(acciones)}")
        return "\n".join(resumen)

    return "\n".join(recomendaciones)



# -------- recomendaciones_finales_frame --------
final_content = tk.Frame(frames["recomendaciones_finales"], bg=BG_COLOR)
final_content.place(relx=0.5, rely=0.5, anchor="center")


tk.Label(final_content, text="Estas son nuestras recomendaciones basadas en tu perfil de inversor",
    font=("Segoe UI", 20, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR, wraplength=600, justify="center").pack(pady=20)




recomendaciones_label = tk.Label(final_content, text="Cargando recomendaciones...", font=("Segoe UI", 14), bg=BG_COLOR, wraplength=600, justify="left")
recomendaciones_label.pack(pady=20)


tk.Button(final_content, text="Ver detalles en el simulador",
    command=lambda: mostrar_frame(frames["simulador"]),
    font=("Segoe UI", 10), bg=ACCENT_COLOR, fg=TEXT_COLOR, relief="flat", padx=20, pady=5).pack()




tk.Button(final_content, text="← Volver al inicio",
    command=lambda: mostrar_frame(frames["main"]),
    font=("Segoe UI", 12, "bold"), bg=PRIMARY_COLOR, fg=TEXT_COLOR, relief="flat", padx=20, pady=15).pack()


def mostrar_recomendaciones():
    texto = generar_recomendaciones()
    recomendaciones_label.config(text=texto)
    mostrar_frame(frames["recomendaciones_finales"])


# -------- detalles_frame --------
detalles_content = tk.Frame(frames["detalles_acciones"], bg=BG_COLOR)
detalles_content.place(relx=0.5, rely=0.5, anchor="center")


tk.Label(detalles_content, text="Detalles de las acciones seleccionadas",
    font=("Segoe UI", 20, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR, wraplength=600, justify="center").pack(pady=20)


tk.Button(detalles_content, text="← Volver",
    command=lambda: mostrar_frame(frames["recomendaciones_finales"]),
    font=("Segoe UI", 12, "bold"), bg=PRIMARY_COLOR, fg=TEXT_COLOR, relief="flat", padx=20, pady=10).pack(pady=20)






# -------- simulador_frame --------
frames["simulador"] = tk.Frame(container, bg=BG_COLOR, width=700, height=400)
frames["simulador"].place(relwidth=1, relheight=1)

simulador_content = tk.Frame(frames["simulador"], bg=BG_COLOR)
simulador_content.place(relx=0.5, rely=0.5, anchor="center")

tk.Label(simulador_content, text="Simulador de Day Trading",
         font=("Segoe UI", 24, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR).pack(pady=20)

tk.Label(simulador_content, text="Aquí podrás gestionar un portafolio temporal de $100.000 mediante operaciones de acciones del mercado seleccionadas",
    font=("Segoe UI", 16), bg=BG_COLOR, fg="black", wraplength=600, justify="center").pack(pady=(0, 30))

tk.Button(simulador_content, text="Buscar acciones en el mercado para invertir",
          command=lambda: mostrar_frame(frames["detalles_simulador"]),
          font=("Segoe UI", 14), bg=ACCENT_COLOR, fg=TEXT_COLOR, padx=20, pady=10).pack(pady=10)

# Botón volver
tk.Button(simulador_content, text="← Volver",
        command=lambda: mostrar_frame(frames["main"]),
        font=("Segoe UI", 12), bg=PRIMARY_COLOR, fg=TEXT_COLOR).pack(pady=10)

# Función para obtener datos en tiempo real de un ticker
def get_stock_data(ticker):
    try:
        url = f"https://www.cnbc.com/quotes/{ticker}"
        driver.get(url)

        # Esperar que cargue el precio
        price = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".QuoteStrip-lastPrice"))
        ).text.strip()

        # Name / Company
        try:
            company = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".QuoteStrip-name"))
            ).text.strip()
        except:
            company = "N/A"

        # Cambio diario
        try:
            change_element = driver.find_element(By.CSS_SELECTOR, ".QuoteStrip-changeUp")
        except:
            change_element = driver.find_element(By.CSS_SELECTOR, ".QuoteStrip-changeDown")

        change_parts = change_element.text.strip().split()
        if len(change_parts) == 2:
            change_price, change_percent = change_parts
        else:
            change_price, change_percent = change_element.text.strip(), "N/A"

        # Volumen
        try:
            volume = driver.find_element(By.CSS_SELECTOR, ".CompanyProfile-officer").text.strip()
        except:
            volume = "N/A"


        # 52 Week Range
        try:
            week_range = driver.find_element(By.CSS_SELECTOR, ".QuoteStrip-fiftyTwoWeekRange").text.strip()
        except:
            week_range = "N/A"

        return f"""
Company: {company}
Ticker: {ticker}
Precio: {price}
Cambio diario: {change_price} ({change_percent})
CEO: {volume}
Rango 52 semanas: {week_range}
"""
    
    except Exception as e:
        return f"Error obteniendo datos de {ticker}: {str(e)}"

def estado_mercado():
    # Hora actual en España
    ahora_esp = datetime.now()

    # Convertir la hora local de NY a española con dilación de 6 horas
    ahora_ny = ahora_esp
    hora_ny = ahora_ny.time()

    apertura = time(9, 30)  # NY
    cierre = time(16, 0)    # NY

    if apertura <= hora_ny <= cierre:
        return "Mercado Abierto", "green"
    else:
        return "Mercado Cerrado", "red"

# -------- Pantalla de Éxito --------
frames["exito"] = tk.Frame(container, bg=BG_COLOR, width=700, height=400)
frames["exito"].place(relwidth=1, relheight=1)

exito_content = tk.Frame(frames["exito"], bg=BG_COLOR)
exito_content.place(relx=0.5, rely=0.5, anchor="center")

exito_label = tk.Label(exito_content, text="Operación realizada con éxito ✅",
                       font=("Segoe UI", 20, "bold"), bg=BG_COLOR, fg="green")
exito_label.pack(pady=20)

exito_detalles = tk.Label(exito_content, text="", font=("Segoe UI", 14), bg=BG_COLOR)
exito_detalles.pack(pady=10)

tk.Button(exito_content, text="Ir al Portafolio",
          command=lambda: [actualizar_portafolio(), mostrar_frame(frames["portafolio"])],
          font=("Segoe UI", 14), bg=PRIMARY_COLOR, fg=TEXT_COLOR).pack(pady=20)

# -------- Función para comprar acciones --------
def comprar_accion(ticker, monto_usd):
    global saldo_actual

    if monto_usd <= 0:
        detalles_text.config(text="Introduce un monto válido en dólares.")
        return

    if monto_usd > saldo_actual:
        detalles_text.config(text="Fondos insuficientes para la compra.")
        return

    data = get_stock_data(ticker)
    try:
        precio_linea = [line for line in data.split("\n") if "Precio:" in line][0]
        precio = float(precio_linea.split(":")[1].replace("$", "").replace(",", "").strip())
    except:
        detalles_text.config(text="No se pudo obtener el precio.")
        return

    cantidad_acciones = monto_usd / precio
    saldo_actual -= monto_usd

    if ticker in portafolio:
        invertido_previo = portafolio[ticker]["precio_promedio"] * portafolio[ticker]["cantidad"]
        nuevo_total = invertido_previo + monto_usd
        nueva_cantidad = portafolio[ticker]["cantidad"] + cantidad_acciones
        portafolio[ticker]["cantidad"] = nueva_cantidad
        portafolio[ticker]["precio_promedio"] = nuevo_total / nueva_cantidad
    else:
        portafolio[ticker] = {"cantidad": cantidad_acciones, "precio_promedio": precio}

    historial_operaciones.append(f"COMPRA: {cantidad_acciones:.2f} {ticker} (${monto_usd:,.2f})")

    saldo_label.config(text=f"Saldo disponible: ${saldo_actual:,.2f}")

    # Mostrar pantalla de éxito
    exito_detalles.config(
        text=f"Has invertido ${monto_usd:,.2f} en {ticker}\n"
             f"Precio de la acción: ${precio:.2f}\n"
             f"Cantidad adquirida: {cantidad_acciones:.2f} acciones"
    )
    mostrar_frame(frames["exito"])


# -------- Función para vender acciones --------
def vender_accion(ticker, monto_usd):
    global saldo_actual, ganancias_realizadas

    if monto_usd <= 0:
        detalles_text.config(text="Introduce un monto válido en dólares.")
        return

    if ticker not in portafolio or portafolio[ticker]["cantidad"] <= 0:
        detalles_text.config(text="No tienes acciones de este ticker.")
        return

    data = get_stock_data(ticker)
    try:
        precio_linea = [line for line in data.split("\n") if "Precio:" in line][0]
        precio = float(precio_linea.split(":")[1].replace("$", "").replace(",", "").strip())
    except:
        detalles_text.config(text="No se pudo obtener el precio.")
        return

    cantidad_acciones_vender = monto_usd / precio

    if cantidad_acciones_vender > portafolio[ticker]["cantidad"]:
        detalles_text.config(text="No tienes suficientes acciones para vender este monto.")
        return

    # ---- CALCULAR GANANCIA O PÉRDIDA ----
    precio_promedio = portafolio[ticker]["precio_promedio"]
    ganancia = (precio - precio_promedio) * cantidad_acciones_vender
    ganancias_realizadas += ganancia  # acumular en el total histórico

    # ---- ACTUALIZAR PORTAFOLIO ----
    saldo_actual += monto_usd
    portafolio[ticker]["cantidad"] -= cantidad_acciones_vender

    if portafolio[ticker]["cantidad"] <= 0:
        del portafolio[ticker]

    historial_operaciones.append(
        f"VENTA: {cantidad_acciones_vender:.2f} {ticker} (${monto_usd:,.2f}) | Ganancia: {ganancia:.2f}$"
    )

    saldo_label.config(text=f"Saldo disponible: ${saldo_actual:,.2f}")

    # Mostrar pantalla de éxito
    exito_detalles.config(
        text=f"Has vendido ${monto_usd:,.2f} en {ticker}\n"
             f"Precio: ${precio:.2f}\n"
             f"Cantidad vendida: {cantidad_acciones_vender:.2f} acciones\n"
             f"Ganancia: {ganancia:.2f}$"
    )
    mostrar_frame(frames["exito"])


# -------- Portafolio Frame --------
frames["portafolio"] = tk.Frame(container, bg=BG_COLOR, width=700, height=400)
frames["portafolio"].place(relwidth=1, relheight=1)

portafolio_content = tk.Frame(frames["portafolio"], bg=BG_COLOR)
portafolio_content.place(relx=0.5, rely=0.5, anchor="center")

portafolio_label = tk.Label(portafolio_content, text="Tu Portafolio", 
                            font=("Segoe UI", 20, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR)
portafolio_label.pack(pady=20)

def mostrar_datos_ticker():
    ticker = ticker_detalles_var.get()
    if not ticker:
        detalles_text.config(text="Selecciona un ticker válido.")
        return

    data = get_stock_data(ticker)

    # Limpiar el frame antes de poner los nuevos widgets
    for widget in frames["datos_ticker"].winfo_children():
        widget.destroy()

    # Título
    tk.Label(frames["datos_ticker"], text=f"Datos de {ticker}",
             font=("Tahoma", 25, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR).pack(pady=20)

    # Datos de la acción
    tk.Label(frames["datos_ticker"], text=data, justify="left",
             font=("Segoe UI", 14), bg=BG_COLOR).pack(pady=10)

    # Campo para introducir monto en dólares
    monto_var = tk.DoubleVar()
    monto_entry = tk.Entry(frames["datos_ticker"], textvariable=monto_var, font=("Segoe UI", 12))
    monto_entry.pack(pady=5)

    tk.Label(frames["datos_ticker"], text="Introduce el monto en dólares ($)", 
            font=("Segoe UI", 10), bg=BG_COLOR).pack(pady=2)

    # Botón de comprar
    tk.Button(frames["datos_ticker"], text="Comprar",
            command=lambda: comprar_accion(ticker, monto_var.get()),
            font=("Segoe UI", 12), bg="green", fg="white").pack(pady=5)

    # Botón de vender
    tk.Button(frames["datos_ticker"], text="Vender",
            command=lambda: vender_accion(ticker, monto_var.get()),
            font=("Segoe UI", 12), bg="red", fg="white").pack(pady=5)


    # Botón volver
    tk.Button(frames["datos_ticker"], text="← Volver",
              command=lambda: mostrar_frame(frames["detalles_simulador"]),
              font=("Segoe UI", 12), bg=PRIMARY_COLOR, fg=TEXT_COLOR).pack(pady=10)

    # Mostrar el frame
    mostrar_frame(frames["datos_ticker"])


# -------- detalles_simulador_frame --------
frames["detalles_simulador"] = tk.Frame(container, bg=BG_COLOR, width=700, height=400)
frames["detalles_simulador"].place(relwidth=1, relheight=1)

detalles_simulador_content = tk.Frame(frames["detalles_simulador"], bg=BG_COLOR)
detalles_simulador_content.place(relx=0.5, rely=0.5, anchor="center")

detalles_text = tk.Label(detalles_simulador_content, text="Selecciona un ticker",
                         font=("Segoe UI", 14), bg=BG_COLOR)
detalles_text.pack(pady=20)

# Botón volver
tk.Button(detalles_simulador_content, text="← Volver",
            command=lambda: mostrar_frame(frames["simulador"]),
            font=("Segoe UI", 12), bg=PRIMARY_COLOR, fg=TEXT_COLOR).pack(pady=10)

btn_mostrar_datos = tk.Button(detalles_simulador_content, text="Buscar acción", command=mostrar_datos_ticker,
                              font=("Segoe UI", 14), bg=ACCENT_COLOR, fg=TEXT_COLOR)
btn_mostrar_datos.pack(pady=10)



ticker_detalles_var = tk.StringVar()
tk.OptionMenu(detalles_simulador_content, ticker_detalles_var,
              *[accion["ticker"] for accion in acciones]).pack(pady=10)


# Mostrar saldo
saldo_label = tk.Label(simulador_content, text=f"Saldo disponible: ${saldo_actual:,.2f}",
                       font=("Segoe UI", 14), bg=BG_COLOR, fg=PRIMARY_COLOR)
saldo_label.pack(pady=10)

tk.Button(simulador_content, text="Ver Portafolio",
          command=lambda: [actualizar_portafolio(), mostrar_frame(frames["portafolio"])],
          font=("Segoe UI", 14), bg=PRIMARY_COLOR, fg=TEXT_COLOR, padx=20, pady=10).pack(pady=10)


# -------- Portafolio Frame --------
frames["portafolio"] = tk.Frame(container, bg=BG_COLOR, width=700, height=400)
frames["portafolio"].place(relwidth=1, relheight=1)

portafolio_content = tk.Frame(frames["portafolio"], bg=BG_COLOR)
portafolio_content.place(relx=0.5, rely=0.5, anchor="center")

portafolio_label = tk.Label(portafolio_content, text="Tu Portafolio", 
                            font=("Segoe UI", 20, "bold"), bg=BG_COLOR, fg=PRIMARY_COLOR)
portafolio_label.pack(pady=20)

def actualizar_portafolio():
    for widget in portafolio_content.winfo_children()[1:]:
        widget.destroy()

    estado_texto, estado_color = estado_mercado()
    tk.Label(portafolio_content, text=estado_texto, font=("Segoe UI", 14, "bold"),
             bg=BG_COLOR, fg=estado_color).pack(pady=5)

    tk.Label(portafolio_content, text=f"Saldo disponible: ${saldo_actual:,.2f}",
             font=("Segoe UI", 14), bg=BG_COLOR).pack(pady=5)

    ganancias_abiertas = 0
    if not portafolio:
        tk.Label(portafolio_content, text="No tienes posiciones abiertas.",
                 font=("Segoe UI", 14), bg=BG_COLOR).pack()
    else:
        for ticker, data in portafolio.items():
            precio_actual_data = get_stock_data(ticker)
            try:
                precio_linea = [line for line in precio_actual_data.split("\n") if "Precio:" in line][0]
                precio_actual = float(precio_linea.split(":")[1].replace("$", "").replace(",", "").strip())
            except:
                precio_actual = data["precio_promedio"]

            valor_actual = data["cantidad"] * precio_actual
            invertido = data["cantidad"] * data["precio_promedio"]
            ganancia = valor_actual - invertido
            ganancias_abiertas += ganancia

            color = "green" if ganancia >= 0 else "red"

            tk.Label(portafolio_content,
                     text=f"{ticker} | Cantidad: {data['cantidad']:.2f} | "
                          f"Promedio: ${data['precio_promedio']:.2f} | "
                          f"Valor actual: ${valor_actual:,.2f} | "
                          f"PnL: {ganancia:,.2f}",
                     font=("Segoe UI", 12), bg=BG_COLOR, fg=color).pack()

    # ---- SUMAR GANANCIAS REALIZADAS + ABIERTAS ----
    ganancia_total = ganancias_realizadas + ganancias_abiertas
    color_total = "green" if ganancia_total >= 0 else "red"

    tk.Label(portafolio_content,
             text=f"Ganancia total: ${ganancia_total:,.2f}",
             font=("Segoe UI", 16, "bold"), bg=BG_COLOR, fg=color_total).pack(pady=10)

    # Botón actualizar
    tk.Button(portafolio_content, text="🔄 Actualizar",
              command=actualizar_portafolio,
              font=("Segoe UI", 12), bg=ACCENT_COLOR, fg=TEXT_COLOR).pack(pady=5)

    # Botón volver
    tk.Button(portafolio_content, text="← Volver",
              command=lambda: mostrar_frame(frames["simulador"]),
              font=("Segoe UI", 12), bg=PRIMARY_COLOR, fg=TEXT_COLOR).pack(pady=20)


# Cerrar ChromeDriver al cerrar la app
def on_closing():
    driver.quit()
    window.destroy()

window.protocol("WM_DELETE_WINDOW", on_closing)


# Iniciar con el frame principal
mostrar_frame(frames["main"])
window.mainloop()