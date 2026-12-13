import os
import streamlit as st

# Configuración de la página web
st.set_page_config(
    page_title="Inicio | Calculadora CO2 - Digital Cleanup Day UNS",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Estilos suaves para métricas y frase destacada del hero
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2.2rem;
        }
        div[data-testid="stMetric"] {
            background-color: rgba(46, 125, 50, 0.08);
            border: 1px solid rgba(46, 125, 50, 0.25);
            padding: 0.75rem 1rem;
            border-radius: 0.75rem;
        }
        .frase-destacada {
            font-size: 2.1rem;
            font-weight: 800;
            line-height: 1.18;
            margin: 0.35rem 0 0.85rem 0;
            background: linear-gradient(90deg, #43a047 0%, #26a69a 55%, #29b6f6 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def ir_a_pagina(ruta_pagina: str, etiqueta_pagina: str):
  if os.path.exists(ruta_pagina):
    st.switch_page(ruta_pagina)
  else:
    st.info(
        f"La sección **{etiqueta_pagina}** (`{ruta_pagina}`) aún no está"
        " guardada en la carpeta `pages/`."
    )


# Encabezado institucional con Logo y Título
col_logo, col_titulo = st.columns([1, 4], vertical_alignment="center")

with col_logo:
  logo_path = None
  for ext in [".png", ".jpg", ".jpeg"]:
    if os.path.exists("logo_uns" + ext):
      logo_path = "logo_uns" + ext
      break

  if logo_path:
    st.image(logo_path, width=210)
  else:
    st.info(
        "💡 (Asegúrate de que tu archivo se llame 'logo_uns.png' o"
        " 'logo_uns.jpg')"
    )

with col_titulo:
  st.caption("UNIVERSIDAD NACIONAL DEL SANTA · II CICLO 2026")
  st.title(
      "🌱 Digital Cleanup Day y la basura digital en la Escuela Académica"
      " Profesional de Ingeniería de Sistemas e Informática"
  )
  st.markdown(
      "**Universidad Nacional del Santa (UNS)** — *Escuela Académica"
      " Profesional de Ingeniería de Sistemas e Informática*"
  )

st.divider()

# Barra lateral informativa y de navegación rápida
with st.sidebar:
  st.markdown("### 🌱 Recorrido del Proyecto")
  st.write(
      "Usa los botones de inicio, el menú lateral o estos accesos rápidos para"
      " recorrer toda la app."
  )
  if st.button("✅ 1. Guía y Checklist", use_container_width=True):
    ir_a_pagina("pages/1_Guia_y_Checklist.py", "1. Guía y Checklist")
  if st.button("🧮 2. Calculadora CO₂", use_container_width=True):
    ir_a_pagina("pages/2_Calculadora_CO2.py", "2. Calculadora CO₂")
  if st.button("📊 3. Resultados UNS", use_container_width=True):
    ir_a_pagina("pages/3_Resultados_UNS.py", "3. Resultados UNS")
  if st.button("🧠 4. Quiz de Hábitos", use_container_width=True):
    ir_a_pagina("pages/4_Quiz_Habitos.py", "4. Quiz de Hábitos")
  if st.button("👥 5. Equipo y Contacto", use_container_width=True):
    ir_a_pagina("pages/5_Equipo_y_Contacto.py", "5. Equipo y Contacto")

  st.divider()
  with st.expander("📌 Factores de referencia"):
    st.write("**Nube:** `0.2095 kg CO₂e/GB/año`")
    st.write("**Local:** `0.0032 kg CO₂e/GB/año`")
    st.caption("Metodología Digital Cleanup Day")

# Bloque principal: Frase llamativa + Botón principal + Foto grupal del equipo
with st.container(border=True):
  col_hero_txt, col_hero_img = st.columns([1.25, 1], vertical_alignment="center")

  with col_hero_txt:
    st.caption("CAMPAÑA DE LIMPIEZA DIGITAL · UNIVERSIDAD NACIONAL DEL SANTA")
    st.markdown(
        '<div class="frase-destacada">Dale un respiro a tu dispositivo y al'
        " planeta</div>",
        unsafe_allow_html=True,
    )
    st.write(
        "La campaña **Digital Cleanup Day** invita a depurar archivos,"
        " correos y datos que ya no necesitas para liberar espacio útil,"
        " mejorar el rendimiento de tus equipos y reducir el gasto energético"
        " asociado al almacenamiento digital."
    )

    if st.button(
        "🚀 Empieza tu limpieza", type="primary", use_container_width=True
    ):
      ir_a_pagina("pages/1_Guia_y_Checklist.py", "1. Guía y Checklist")

  with col_hero_img:
    foto_grupal_path = None
    for nombre_base in ["FotoGrupal", "foto_grupal", "fotogrupal"]:
      for ext in [".png", ".jpg", ".jpeg", ".PNG", ".JPG", ".JPEG"]:
        candidato = nombre_base + ext
        if os.path.exists(candidato):
          foto_grupal_path = candidato
          break
      if foto_grupal_path:
        break

    if foto_grupal_path:
      st.image(
          foto_grupal_path,
          caption=(
              "Equipo del proyecto — II Ciclo Ingeniería de Sistemas e"
              " Informática · UNS"
          ),
          use_container_width=True,
      )
    else:
      st.info(
          "📸 Coloca **'FotoGrupal.png'** en la carpeta del proyecto para"
          " mostrar aquí la imagen del equipo."
      )

# Acceso directo a las 5 páginas desde la portada
st.markdown("### 🧭 Acceso directo a las secciones")
p_col1, p_col2, p_col3, p_col4, p_col5 = st.columns(5)

with p_col1:
  if st.button(
      "✅ 1. Guía y Checklist", type="primary", use_container_width=True
  ):
    ir_a_pagina("pages/1_Guia_y_Checklist.py", "1. Guía y Checklist")

with p_col2:
  if st.button("🧮 2. Calculadora CO₂", use_container_width=True):
    ir_a_pagina("pages/2_Calculadora_CO2.py", "2. Calculadora CO₂")

with p_col3:
  if st.button("📊 3. Resultados UNS", use_container_width=True):
    ir_a_pagina("pages/3_Resultados_UNS.py", "3. Resultados UNS")

with p_col4:
  if st.button("🧠 4. Quiz de Hábitos", use_container_width=True):
    ir_a_pagina("pages/4_Quiz_Habitos.py", "4. Quiz de Hábitos")

with p_col5:
  if st.button("👥 5. Equipo y Contacto", use_container_width=True):
    ir_a_pagina("pages/5_Equipo_y_Contacto.py", "5. Equipo y Contacto")

st.write("")

# Bloques informativos en pestañas para mantener la portada ordenada
tab1, tab2, tab3 = st.tabs([
    "🗑️ ¿Qué es la basura digital?",
    "🌍 ¿Qué es el Digital Cleanup Day?",
    "⚡ Impacto ambiental",
])

with tab1:
  st.markdown("### ¿Qué es la basura digital?")
  st.write(
      "Es todo archivo, dato o registro acumulado en nuestros dispositivos o"
      " cuentas en la nube que ya no aporta valor, rara vez se consulta y"
      " ocupa espacio innecesario."
  )
  c_b1, c_b2 = st.columns(2)
  with c_b1:
    with st.container(border=True):
      st.markdown("**📸 Fotos y videos repetidos**")
      st.write(
          "Capturas de pantalla antiguas, memes, estados guardados y ráfagas"
          " duplicadas que saturan celulares y respaldos."
      )
      st.markdown("**📧 Correos publicitarios y no leídos**")
      st.write(
          "Boletines, promociones y notificaciones viejas con adjuntos pesados"
          " que se quedan olvidados en la bandeja."
      )
  with c_b2:
    with st.container(border=True):
      st.markdown("**📥 Descargas antiguas**")
      st.write(
          "Instaladores, copias repetidas de PDFs, guías o archivos comprimidos"
          " que ya cumplieron su función."
      )
      st.markdown("**📱 Apps y archivos sin uso**")
      st.write(
          "Aplicaciones instaladas 'por si acaso', carpetas de ciclos pasados"
          " o versiones duplicadas de un mismo trabajo."
      )

with tab2:
  st.markdown("### ¿Qué es el Digital Cleanup Day?")
  with st.container(border=True):
    st.write(
        "Es una iniciativa global enfocada en concienciar sobre el peso"
        " ambiental y operativo de los datos digitales, promoviendo jornadas"
        " prácticas para depurar información en computadoras, teléfonos,"
        " correos y servicios en la nube."
    )
    st.markdown(
        "* **¿Quién la promueve?** Surge de redes y organizaciones"
        " vinculadas a la acción ambiental y digital (como el movimiento *Let's"
        " Do It* / *Digital Cleanup* a nivel internacional) y se adapta en"
        " universidades y comunidades para fomentar hábitos responsables."
    )
    st.markdown(
        "* **¿Cuándo se celebra?** Se realiza anualmente en torno a una"
        " jornada mundial dedicada a la limpieza digital (habitualmente en"
        " marzo y/o septiembre según convocatorias y campañas locales), además"
        " de impulsarse en actividades académicas puntuales."
    )

with tab3:
  st.markdown("### Impacto ambiental del almacenamiento digital")
  with st.container(border=True):
    st.write(
        "Aunque los archivos sean 'intangibles', guardarlos, respaldarlos y"
        " moverlos por internet requiere infraestructura física real: centros de"
        " datos encendidos de forma continua, sistemas de refrigeración y"
        " redes de transmisión."
    )
    st.write(
        "Cuando conservamos grandes volúmenes de datos innecesarios en la"
        " nube, se mantiene una demanda energética asociada a su"
        " almacenamiento y disponibilidad. Como referencia metodológica de"
        " nube, se maneja un orden de magnitud cercano a **~0,2 kg"
        " CO₂e/GB/año** (`0.2095 kg CO₂e/GB/año` en el factor aplicado), y en"
        " dispositivos locales el impacto directo de red es mucho menor"
        " (`0.0032 kg CO₂e/GB/año` referencial), ganando sobre todo en"
        " fluidez y espacio libre del equipo."
    )

# Resumen rápido de resultados del estudio en la UNS
st.markdown("### 📊 Panorama del Estudio en la UNS")
m1, m2, m3, m4 = st.columns(4)
with m1:
  st.metric(label="📋 Encuestados", value="53")
with m2:
  st.metric(label="👥 Participantes (Pre/Post)", value="6")
with m3:
  st.metric(label="📦 Espacio Liberado", value="33,06 GB")
with m4:
  st.metric(label="🌱 Ahorro Estimado", value="2,0780 kg CO₂e/año")