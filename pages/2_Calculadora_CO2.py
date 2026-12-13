import os
import pandas as pd
import streamlit as st

# Configuración de la página web
st.set_page_config(
    page_title="Calculadora CO2 - Digital Cleanup Day UNS",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Pequeño ajuste CSS para darle más aire visual a tarjetas y títulos
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.8rem;
            padding-bottom: 2rem;
        }
        div[data-testid="stMetric"] {
            background-color: rgba(46, 125, 50, 0.06);
            border: 1px solid rgba(46, 125, 50, 0.20);
            padding: 0.75rem 1rem;
            border-radius: 0.75rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Encabezado institucional con Logo ampliado y Título en columnas
col_logo, col_titulo = st.columns([1, 4], vertical_alignment="center")

with col_logo:
  logo_path = None
  for ext in [".png", ".jpg", ".jpeg"]:
    if os.path.exists("logo_uns" + ext):
      logo_path = "logo_uns" + ext
      break

  if logo_path:
    st.image(logo_path, width=220)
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

# Menú lateral para elegir qué ver
with st.sidebar:
  st.markdown("### 🧭 Navegación del Sistema")
  menu = st.radio(
      "Selecciona una vista:",
      [
          "🌍 Calculadora de Reducción por Dispositivo/Plataforma",
          "📊 Comparativa Pretest / Posttest (6 Estudiantes)",
      ],
      label_visibility="collapsed",
  )

  st.divider()
  with st.expander("📌 Factores de referencia"):
    st.write("**Nube:** `0.2095 kg CO₂e/GB/año`")
    st.write("**Local:** `0.0032 kg CO₂e/GB/año`")
    st.caption("Metodología Digital Cleanup Day")

# Factores oficiales según la metodología de Digital Cleanup Day
FACTOR_NUBE = 0.2095  # kg CO2e/GB/año
FACTOR_LOCAL = 0.0032  # kg CO2e/GB/año

if menu == "🌍 Calculadora de Reducción por Dispositivo/Plataforma":
  st.subheader("Calculadora de Impacto Detallada por Origen de Datos")
  st.info(
      "💡 Selecciona dónde eliminaste la basura digital (Nube o Dispositivos"
      " Locales) e ingresa el almacenamiento inicial y actual para calcular el"
      " impacto real y potencial."
  )

  with st.container(border=True):
    opciones_alm = [
        "☁️ Nube (Google Drive / OneDrive)",
        "💻 Almacenamiento Local (PC / Laptop / Celular)",
    ]

    # Usa segmented_control si está disponible en tu versión de Streamlit
    if hasattr(st, "segmented_control"):
      tipo_almacenamiento = st.segmented_control(
          "Seleccione el tipo de almacenamiento o plataforma:",
          options=opciones_alm,
          default=opciones_alm[0],
      )
      if not tipo_almacenamiento:
        tipo_almacenamiento = opciones_alm[0]
    else:
      tipo_almacenamiento = st.selectbox(
          "Seleccione el tipo de almacenamiento o plataforma:",
          opciones_alm,
      )

    col_in1, col_in2 = st.columns(2)
    with col_in1:
      almacenamiento_inicial = st.number_input(
          "¿Cuántas gigas ocupabas inicialmente? (GB):",
          min_value=0.0,
          max_value=10000.0,
          value=50.0,
          step=0.5,
      )
    with col_in2:
      almacenamiento_actual = st.number_input(
          "¿Cuántas gigas ocupas actualmente? (GB):",
          min_value=0.0,
          max_value=10000.0,
          value=20.0,
          step=0.5,
      )

    calcular_btn = st.button(
        "🚀 Calcular Reducción y Emisiones", type="primary", use_container_width=True
    )

  if calcular_btn:
    espacio_liberado = almacenamiento_inicial - almacenamiento_actual

    if espacio_liberado > 0:
      pct_reduccion = (
          (espacio_liberado / almacenamiento_inicial) * 100
          if almacenamiento_inicial > 0
          else 0.0
      )

      if "Nube" in tipo_almacenamiento:
        huella_o_reduccion = espacio_liberado * FACTOR_NUBE
        km_auto = (huella_o_reduccion * 1000) / 120.0

        st.success(
            f"🎉 **¡Felicidades, usted liberó {espacio_liberado:.2f} GB en la"
            " nube y con eso contribuyó a la reducción de emisión de CO₂ y"
            " gasto energético innecesario!**"
        )

        with st.container(border=True):
          st.markdown("### 📊 Desglose del Impacto en la Nube")
          col1, col2, col3 = st.columns(3)
          with col1:
            st.metric(
                label="📦 Nube Liberada",
                value=f"{espacio_liberado:.2f} GB",
                delta=f"-{pct_reduccion:.1f}% de espacio",
                delta_color="normal",
            )
          with col2:
            st.metric(
                label="🌱 Reducción Potencial Anual",
                value=f"{huella_o_reduccion:.4f} kg CO₂e/año",
            )
          with col3:
            st.metric(
                label="🚗 Equivalente en Auto", value=f"{km_auto:.2f} km"
            )

          st.progress(
              min(max(pct_reduccion / 100.0, 0.0), 1.0),
              text=f"Proporción de almacenamiento inicial liberada: {pct_reduccion:.1f}%",
          )

        with st.expander("📖 Ver nota metodológica"):
          st.markdown(
              f"* **Metodología aplicada:** Se utilizó el factor de la nube de"
              f" **{FACTOR_NUBE} kg CO₂e/GB/año** (Metodología Digital Cleanup"
              " Day Francia). Atribuido directamente a la menor exigencia de"
              " energía en servidores remotos."
          )

      else:
        huella_local = espacio_liberado * FACTOR_LOCAL

        st.success(
            f"🎉 **¡Felicidades! Has liberado {espacio_liberado:.2f} gigas de"
            " almacenamiento. Contribuiste a mejorar la gestión de tus"
            " archivos digitales, recuperar espacio de almacenamiento y"
            " mantener tu dispositivo más organizado.**"
        )

        with st.container(border=True):
          st.markdown("### 📊 Desglose de Almacenamiento Local")
          col1, col2 = st.columns(2)
          with col1:
            st.metric(
                label="📦 Almacenamiento Local Liberado",
                value=f"{espacio_liberado:.2f} GB",
                delta=f"-{pct_reduccion:.1f}% de espacio",
                delta_color="normal",
            )
          with col2:
            st.metric(
                label="📉 Huella Asociada Referencial",
                value=f"{huella_local:.4f} kg CO₂e/año",
            )

          st.progress(
              min(max(pct_reduccion / 100.0, 0.0), 1.0),
              text=f"Proporción de almacenamiento inicial liberada: {pct_reduccion:.1f}%",
          )

        with st.expander("📖 Ver nota metodológica"):
          st.markdown(
              f"* **Nota metodológica:** Se calcula una huella de referencia de"
              f" **{FACTOR_LOCAL} kg CO₂e/GB/año** para dispositivos locales,"
              " con una reducción efectiva estimada de **0 kg CO₂e/año** en"
              " emisiones directas de red, enfocando el valor en la"
              " optimización del equipo."
          )
    else:
      st.warning(
          "⚠️ **Lamentablemente, usted no liberó la suficiente cantidad de"
          " almacenamiento y no contribuyó a la reducción de emisiones de CO₂"
          " y gasto energético innecesario.**"
      )

elif menu == "📊 Comparativa Pretest / Posttest (6 Estudiantes)":
  st.subheader(
      "Registro y Evaluación Experimental de la Muestra (N = 6 Estudiantes)"
  )
  st.write(
      "Evaluación global del grupo considerando almacenamiento en la nube y"
      " factores oficiales estandarizados."
  )

  # Datos base de los 6 estudiantes enfocados en la nube
  data_base = pd.DataFrame({
      "Estudiante": [
          "Estudiante 1",
          "Estudiante 2",
          "Estudiante 3",
          "Estudiante 4",
          "Estudiante 5",
          "Estudiante 6",
      ],
      "Pretest Nube (GB Ocupados)": [60.0, 80.0, 45.0, 95.0, 50.0, 70.0],
      "Posttest Nube (GB Ocupados)": [20.0, 30.0, 15.0, 35.0, 20.0, 25.0],
  })

  permitir_edicion = st.toggle(
      "✏️ Editar valores de Pretest / Posttest directamente", value=False
  )

  if permitir_edicion:
    df_edit = st.data_editor(
        data_base,
        use_container_width=True,
        hide_index=True,
        num_rows="fixed",
    )
  else:
    df_edit = data_base.copy()

  df = df_edit.copy()
  df["Reducción Nube (GB)"] = (
      df["Pretest Nube (GB Ocupados)"] - df["Posttest Nube (GB Ocupados)"]
  )
  df["Reducción Potencial CO2 (kg/año)"] = (
      df["Reducción Nube (GB)"] * FACTOR_NUBE
  )

  if not permitir_edicion:
    st.dataframe(df, use_container_width=True, hide_index=True)

  # Métricas globales del grupo
  total_reducido = df["Reducción Nube (GB)"].sum()
  total_co2_kg = df["Reducción Potencial CO2 (kg/año)"].sum()
  promedio_gb = df["Reducción Nube (GB)"].mean()

  st.divider()
  col_a, col_b, col_c = st.columns(3)
  with col_a:
    st.metric(
        label="📦 Nube Total Eliminada (Grupo)", value=f"{total_reducido:.2f} GB"
    )
  with col_b:
    st.metric(
        label="🌱 Reducción Potencial Total (Grupo)",
        value=f"{total_co2_kg:.2f} kg CO₂e/año",
    )
  with col_c:
    st.metric(
        label="📊 Promedio Eliminado por Estudiante",
        value=f"{promedio_gb:.2f} GB",
    )

  # Gráficos comparativos en pestañas
  st.markdown("### 📈 Visualización de Resultados")
  tab_gb, tab_co2 = st.tabs(
      ["GB Ocupados (Pretest vs Posttest)", "Reducción de CO₂e por Estudiante"]
  )

  with tab_gb:
    chart_data = df.set_index("Estudiante")[
        ["Pretest Nube (GB Ocupados)", "Posttest Nube (GB Ocupados)"]
    ]
    st.bar_chart(chart_data)

  with tab_co2:
    co2_data = df.set_index("Estudiante")[["Reducción Potencial CO2 (kg/año)"]]
    st.bar_chart(co2_data)

  st.download_button(
      label="⬇️ Descargar tabla comparativa (CSV)",
      data=df.to_csv(index=False).encode("utf-8"),
      file_name="comparativa_pretest_posttest_uns.csv",
      mime="text/csv",
  )
