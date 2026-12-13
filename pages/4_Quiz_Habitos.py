import os
import streamlit as st

st.set_page_config(
    page_title="Quiz de Hábitos Digitales | Digital Cleanup Day UNS",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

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
  st.caption("AUTOEVALUACIÓN · DIGITAL CLEANUP DAY UNS")
  st.title("🧠 Quiz de Hábitos Digitales")
  st.markdown(
      "Responde estas **5 preguntas** para identificar cómo gestionas tu"
      " espacio digital y qué mejorar primero."
  )

st.divider()

preguntas = [
    {
        "id": "q1",
        "titulo": (
            "1. Cuando descargas archivos, guías o instaladores en tu laptop o"
            " celular, ¿qué sueles hacer?"
        ),
        "opciones": [
            (
                "Los dejo acumulados en Descargas sin revisar ni borrar",
                0,
                "Depurar Descargas y borrar duplicados o instaladores viejos"
                " libera espacio rápido.",
            ),
            (
                "A veces borro algo cuando el equipo se llena o va lento",
                1,
                "Hacer revisiones periódicas evita llegar al límite de"
                " espacio.",
            ),
            (
                "Reviso, muevo lo útil a su carpeta y elimino lo que ya no"
                " sirve",
                2,
                "¡Excelente! Mantener Descargas ordenada evita acumulación"
                " innecesaria.",
            ),
        ],
    },
    {
        "id": "q2",
        "titulo": (
            "2. ¿Cómo manejas tu almacenamiento en la nube (Google Drive,"
            " OneDrive, Google Fotos)?"
        ),
        "opciones": [
            (
                "Subo y guardo de todo sin revisar duplicados ni archivos"
                " antiguos",
                0,
                "La nube tiene mayor factor de emisión por GB/año (~0,2095 kg"
                " CO₂e/GB/año), por lo que limpiar ahí tiene alto impacto.",
            ),
            (
                "Solo reviso cuando me avisan que queda poco espacio",
                1,
                "Revisar archivos pesados y copias antiguas en la nube con"
                " regularidad reduce cuota y energía.",
            ),
            (
                "Reviso periódicamente archivos duplicados, versiones viejas y"
                " espacio ocupado",
                2,
                "Muy buen hábito: cuidas tanto tu cuota en la nube como el"
                " impacto energético asociado.",
            ),
        ],
    },
    {
        "id": "q3",
        "titulo": (
            "3. ¿Qué ocurre con las papeleras (PC, celular, nube o correo) y"
            " carpetas de spam?"
        ),
        "opciones": [
            (
                "Casi nunca las vacío; se quedan llenas por semanas o meses",
                0,
                "Mientras no vacías la papelera, los archivos siguen ocupando"
                " espacio real.",
            ),
            (
                "Las vacío de vez en cuando cuando me acuerdo",
                1,
                "Vaciar la papelera al terminar una limpieza asegura que el"
                " espacio quede realmente libre.",
            ),
            (
                "Reviso y vacío las papeleras tras confirmar que no necesito"
                " esos archivos",
                2,
                "¡Muy bien! Cerrar el ciclo vaciando papeleras consolida la"
                " limpieza.",
            ),
        ],
    },
    {
        "id": "q4",
        "titulo": (
            "4. ¿Cómo está tu bandeja de correo electrónico (promociones,"
            " boletines y adjuntos)?"
        ),
        "opciones": [
            (
                "Tengo miles de correos sin leer, promos antiguas y adjuntos"
                " pesados acumulados",
                0,
                "Filtrar promociones viejas y correos con adjuntos grandes"
                " aligera el correo.",
            ),
            (
                "Borro algunos correos de vez en cuando cuando busco algo",
                1,
                "Dedicar unos minutos a limpiar boletines antiguos mejora el"
                " orden de tu cuenta.",
            ),
            (
                "Depuro promociones, cancelo suscripciones que no leo y limpio"
                " adjuntos viejos",
                2,
                "Excelente práctica para evitar acumulación digital en el"
                " correo.",
            ),
        ],
    },
    {
        "id": "q5",
        "titulo": (
            "5. Antes de borrar archivos o hacer una limpieza profunda, ¿qué"
            " precauciones tomas?"
        ),
        "opciones": [
            (
                "Borro sin revisar respaldos y a veces pierdo archivos"
                " importantes",
                0,
                "Respaldar primero tus trabajos, fotos o documentos clave es la"
                " regla de oro.",
            ),
            (
                "Respaldo solo cuando se trata de trabajos muy grandes",
                1,
                "Verifica siempre que tus respaldos estén actualizados antes de"
                " eliminar.",
            ),
            (
                "Siempre respaldo lo importante y reviso antes de eliminar en"
                " definitivo",
                2,
                "¡Gran hábito! Limpiar de forma segura evita pérdidas"
                " accidentales.",
            ),
        ],
    },
]

puntaje_maximo = len(preguntas) * 2  # 10 puntos en total

with st.form("form_quiz_habitos"):
  respuestas_usuario = {}
  for p in preguntas:
    st.markdown(f"**{p['titulo']}**")
    etiquetas = [op[0] for op in p["opciones"]]
    seleccion = st.radio(
        label=p["titulo"],
        options=etiquetas,
        index=1,
        key=f"radio_{p['id']}",
        label_visibility="collapsed",
    )
    respuestas_usuario[p["id"]] = seleccion
    st.write("")

  enviar_quiz = st.form_submit_button(
      "🎯 Ver mi diagnóstico", type="primary", use_container_width=True
  )

if enviar_quiz:
  puntaje = 0
  recomendaciones = []

  for p in preguntas:
    elegido = respuestas_usuario[p["id"]]
    for texto_op, pts, rec in p["opciones"]:
      if texto_op == elegido:
        puntaje += pts
        if pts < 2:
          recomendaciones.append(rec)

  st.session_state["quiz_resultado"] = {
      "puntaje": puntaje,
      "recomendaciones": recomendaciones,
  }

if "quiz_resultado" in st.session_state:
  puntaje = st.session_state["quiz_resultado"]["puntaje"]
  recomendaciones = st.session_state["quiz_resultado"]["recomendaciones"]
  pct_habito = (puntaje / puntaje_maximo) * 100

  st.divider()
  st.subheader("📋 Resultado de tu Quiz")

  r1, r2 = st.columns(2)
  with r1:
    st.metric(
        label="🏆 Puntaje obtenido", value=f"{puntaje} / {puntaje_maximo} pts"
    )
  with r2:
    st.metric(label="📈 Índice de hábito digital", value=f"{pct_habito:.0f}%")

  st.progress(puntaje / puntaje_maximo)

  with st.container(border=True):
    if puntaje >= 8:
      st.success("### 🌟 Hábito Digital Consciente")
      st.write(
          "Ya cuentas con muy buenas prácticas para ordenar archivos, cuidar"
          " tu almacenamiento y evitar basura digital innecesaria. Mantener"
          " esta constancia ayuda a que tus dispositivos rindan mejor y reduce"
          " el gasto energético asociado a datos sin uso."
      )
    elif puntaje >= 4:
      st.info("### 🌱 Limpiador en Proceso")
      st.write(
          "Tienes una base interesante, pero aún quedan espacios donde se"
          " acumula basura digital (como descargas antiguas, correos o"
          " papeleras sin vaciar). Una jornada breve con el checklist puede"
          " marcar una gran diferencia."
      )
    else:
      st.warning("### ⚡ Explorador en Formación")
      st.write(
          "Tu dispositivo o nube probablemente acumulan bastantes archivos,"
          " duplicados o correos que ya no necesitas. ¡Es el momento ideal para"
          " hacer tu primera limpieza ordenada!"
      )

    if recomendaciones:
      st.markdown("**Acciones sugeridas según tus respuestas:**")
      for rec in recomendaciones:
        st.markdown(f"* {rec}")

  col_a1, col_a2 = st.columns(2)
  with col_a1:
    if os.path.exists("pages/1_Guia_y_Checklist.py"):
      if st.button(
          "✅ Ir a la Guía y Checklist",
          type="primary",
          use_container_width=True,
      ):
        st.switch_page("pages/1_Guia_y_Checklist.py")
  with col_a2:
    if os.path.exists("pages/2_Calculadora_CO2.py"):
      if st.button(
          "🧮 Ir a la Calculadora de CO₂", use_container_width=True
      ):
        st.switch_page("pages/2_Calculadora_CO2.py")
