import os
import streamlit as st

st.set_page_config(
    page_title="Guía y Checklist | Digital Cleanup Day UNS",
    page_icon="✅",
    layout="wide",
    initial_sidebar_state="expanded",
)

FACTOR_NUBE = 0.2095  # kg CO2e/GB/año
FACTOR_LOCAL = 0.0032  # kg CO2e/GB/año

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
    </style>
    """,
    unsafe_allow_html=True,
)

# Encabezado institucional compacto
col_logo, col_titulo = st.columns([1, 4], vertical_alignment="center")
with col_logo:
  logo_path = None
  for ext in [".png", ".jpg", ".jpeg"]:
    if os.path.exists("logo_uns" + ext):
      logo_path = "logo_uns" + ext
      break
  if logo_path:
    st.image(logo_path, width=160)

with col_titulo:
  st.caption("GUÍA PRÁCTICA · DIGITAL CLEANUP DAY UNS")
  st.title("✅ Guía Paso a Paso y Checklist Interactivo")
  st.markdown(
      "Depura tus dispositivos, nube y correo de forma ordenada y mide tu"
      " avance."
  )

st.divider()

# 1. Recomendación obligatoria de respaldo antes de borrar
st.warning(
    "⚠️ **Antes de borrar cualquier archivo:** haz un respaldo de lo"
    " importante (entregables académicos, códigos, fotos personales, documentos"
    " o cuentas clave). Revisa bien antes de vaciar papeleras para evitar"
    " pérdidas accidentales."
)

# 2. Guía paso a paso por entorno
st.subheader("🧭 Guía paso a paso para tu limpieza digital")
st.write(
    "Selecciona el entorno que vas a revisar y sigue las acciones recomendadas:"
)

tab_cel, tab_lap, tab_nube, tab_mail = st.tabs([
    "📱 Celular",
    "💻 Laptop",
    "☁️ Nube",
    "📧 Correo",
])

with tab_cel:
  with st.container(border=True):
    st.markdown("#### Limpieza en el celular")
    st.markdown(
        "* **Fotos y videos duplicados:** elimina capturas de pantalla viejas,"
        " memes repetidos, videos pesados de chats y ráfagas borrosas."
    )
    st.markdown(
        "* **Carpetas de mensajería y descargas:** revisa archivos recibidos"
        " que ya no necesitas y borra instaladores o PDFs duplicados."
    )
    st.markdown(
        "* **Aplicaciones sin uso:** desinstala apps que no abres hace meses"
        " y limpia caché residual desde ajustes si corresponde."
    )

with tab_lap:
  with st.container(border=True):
    st.markdown("#### Limpieza en la laptop")
    st.markdown(
        "* **Carpeta Descargas:** ordena o elimina instaladores (`.exe`, `.msi`),"
        " archivos comprimidos antiguos y copias repetidas."
    )
    st.markdown(
        "* **Archivos pesados y carpetas viejas:** identifica videos, máquinas"
        " virtuales, grabaciones o carpetas de ciclos pasados que ya están"
        " respaldadas."
    )
    st.markdown(
        "* **Papelera de reciclaje:** una vez verificado que no necesitas lo"
        " eliminado, vacía la papelera para liberar espacio real en disco."
    )

with tab_nube:
  with st.container(border=True):
    st.markdown("#### Limpieza en la nube (Google Drive / OneDrive)")
    st.markdown(
        "* **Archivos duplicados y borradores:** borra copias antiguas, versiones"
        " intermedias sin uso y archivos compartidos que ya no consultabas."
    )
    st.markdown(
        "* **Elementos grandes y copias de respaldo viejas:** filtra por tamaño"
        " y elimina backups obsoletos de teléfonos o equipos anteriores."
    )
    st.markdown(
        "* **Papelera de la nube:** recuerda que los archivos en la papelera de"
        " Drive o OneDrive **siguen ocupando cuota** hasta que los vacías."
    )

with tab_mail:
  with st.container(border=True):
    st.markdown("#### Limpieza en el correo electrónico")
    st.markdown(
        "* **Correos promocionales y boletines:** elimina notificaciones"
        " antiguas, ofertas vencidas y suscripciones que ya no lees."
    )
    st.markdown(
        "* **Mensajes con adjuntos pesados:** busca correos antiguos con"
        " archivos grandes que ya guardaste en otro lado."
    )
    st.markdown(
        "* **Spam y Papelera:** vacía carpetas de correo no deseado y"
        " eliminados para completar la limpieza."
    )

st.divider()

# 3. Checklist interactivo
st.subheader("☑️ Checklist interactivo de avance")
st.write(
    "Marca cada tarea que completes para ver tu progreso en tiempo real."
)

tareas_por_grupo = {
    "📱 Celular": [
        "Respaldé fotos y datos importantes del celular",
        "Eliminé fotos, capturas y videos repetidos o innecesarios",
        "Desinstalé apps sin uso y limpié archivos residuales",
    ],
    "💻 Laptop": [
        "Respaldé mis archivos académicos y proyectos importantes",
        "Depuré la carpeta Descargas y archivos antiguos/pesados",
        "Vaciamos o revisé la Papelera de reciclaje",
    ],
    "☁️ Nube": [
        "Revisé y eliminé archivos duplicados o viejos en Drive/OneDrive",
        "Borré respaldos obsoletos o archivos grandes sin uso",
        "Vacié la Papelera de la nube para liberar espacio real",
    ],
    "📧 Correo": [
        "Eliminé correos promocionales, avisos o boletines antiguos",
        "Limpié mensajes viejos con adjuntos pesados innecesarios",
        "Vacié Spam y Papelera del correo",
    ],
}

todas_las_tareas = [
    tarea for grupo in tareas_por_grupo.values() for tarea in grupo
]

# Inicializa estado de casillas si no existe
for idx in range(len(todas_las_tareas)):
  key_chk = f"chk_tarea_{idx}"
  if key_chk not in st.session_state:
    st.session_state[key_chk] = False


def reiniciar_checklist():
  for idx in range(len(todas_las_tareas)):
    st.session_state[f"chk_tarea_{idx}"] = False


col_chk1, col_chk2 = st.columns(2)
indice_global = 0
grupos_lista = list(tareas_por_grupo.items())

for i, (nombre_grupo, lista_tareas) in enumerate(grupos_lista):
  columna_destino = col_chk1 if i % 2 == 0 else col_chk2
  with columna_destino:
    with st.container(border=True):
      st.markdown(f"**{nombre_grupo}**")
      for tarea in lista_tareas:
        st.checkbox(tarea, key=f"chk_tarea_{indice_global}")
        indice_global += 1

completadas = sum(
    1 for idx in range(len(todas_las_tareas)) if st.session_state[f"chk_tarea_{idx}"]
)
total_tareas = len(todas_las_tareas)
porcentaje_avance = (completadas / total_tareas) if total_tareas > 0 else 0.0

col_prog, col_reset = st.columns([4, 1], vertical_alignment="center")
with col_prog:
  st.progress(
      porcentaje_avance,
      text=(
          f"Avance del checklist: {completadas} de {total_tareas} tareas"
          f" completadas ({porcentaje_avance * 100:.0f}%)"
      ),
  )
with col_reset:
  st.button(
      "🔄 Reiniciar",
      on_click=reiniciar_checklist,
      use_container_width=True,
  )

st.divider()

# 4. Mejora extra: Estimación de GB a liberar vinculada a la Calculadora de CO2
st.subheader("🎯 Estimación rápida de espacio a liberar")
st.write(
    "Si ya calculaste aproximadamente cuántos GB vas a limpiar (o ya"
    " limpiaste), anótalo aquí para ver una estimación previa y llevarlo a la"
    " calculadora."
)

if "gb_estimados_limpieza" not in st.session_state:
  st.session_state.gb_estimados_limpieza = 5.0
if "entorno_estimado_limpieza" not in st.session_state:
  st.session_state.entorno_estimado_limpieza = "☁️ Nube"

with st.container(border=True):
  col_est1, col_est2 = st.columns(2)
  with col_est1:
    entorno_sel = st.selectbox(
        "¿Dónde estimas liberar espacio?",
        ["☁️ Nube", "💻 Almacenamiento Local"],
        index=(
            0
            if st.session_state.entorno_estimado_limpieza == "☁️ Nube"
            else 1
        ),
    )
  with col_est2:
    gb_est = st.number_input(
        "¿Cuántos GB estimas liberar?",
        min_value=0.0,
        max_value=10000.0,
        value=float(st.session_state.gb_estimados_limpieza),
        step=0.5,
    )

  st.session_state.entorno_estimado_limpieza = entorno_sel
  st.session_state.gb_estimados_limpieza = gb_est

  factor_usado = FACTOR_NUBE if "Nube" in entorno_sel else FACTOR_LOCAL
  ahorro_estimado = gb_est * factor_usado

  m_est1, m_est2 = st.columns(2)
  with m_est1:
    st.metric(label="📦 GB Estimados a Liberar", value=f"{gb_est:.2f} GB")
  with m_est2:
    st.metric(
        label="🌱 Impacto Anual Estimado",
        value=f"{ahorro_estimado:.4f} kg CO₂e/año",
    )

  ruta_calc = "pages/2_Calculadora_CO2.py"
  if st.button(
      "🧮 Ir a la Calculadora de CO₂ con este valor",
      type="primary",
      use_container_width=True,
  ):
    if os.path.exists(ruta_calc):
      st.switch_page(ruta_calc)
    else:
      st.info(
          "Tu estimación de"
          f" **{gb_est:.2f} GB** en **{entorno_sel}** quedó guardada. En"
          " cuanto creemos **pages/2_Calculadora_CO2.py**, este botón te"
          " llevará directo allá."
      )
