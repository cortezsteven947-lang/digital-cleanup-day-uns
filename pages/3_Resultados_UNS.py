import os
import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Resultados UNS | Digital Cleanup Day UNS",
    page_icon="📊",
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
  st.caption("RESULTADOS DEL ESTUDIO · DIGITAL CLEANUP DAY UNS")
  st.title("📊 Nuestros Resultados en la UNS")
  st.markdown(
      "Consolidado de la evaluación preexperimental (**n = 6**), diagnóstico"
      " (**53 encuestados**) y estimación de $\\text{CO}_2\\text{e}$."
  )

st.divider()

# Datos exactos de los 6 participantes (18 y 20 de noviembre de 2026)
participantes_data = [
    {
        "participante": "Rodríguez Siccha Diego Valentino",
        "aplicador": "Molina Polo Ángel Gabriel",
        "fecha": "18/11/2026",
        "dispositivo": "Laptop (250 GB)",
        "pretest_gb": 225.00,
        "postest_gb": 210.00,
        "variacion_texto": "-15 GB (-6,67%)",
        "pct_reduccion_ocupado": 6.67,
        "gb_liberado": 15.00,
        "gb_local": 15.00,
        "gb_nube": 0.00,
        "co2_anual_kg": 0.0480,
        "libre_ini_pct": 10.00,
        "libre_fin_pct": 16.00,
        "pp_libre": 6.00,
        "apps_pre": "4",
        "apps_post": "0",
        "archivos_rango": "Entre 50 y 200 → Entre 50 y 200",
        "papelera": "De archivos acumulados a Vacía (0)",
        "analisis": (
            "Su laptop bajó de 225 GB (90,00%) a 210 GB (84,00%), liberando 15"
            " GB locales (−6,67% del ocupado). Las apps/duplicados bajaron de 4"
            " a 0 y se vació la papelera; el rango de archivos sin uso se"
            " mantuvo entre 50 y 200."
        ),
        "interviniente": (
            "Partía con solo 10,00% libre (25 GB de 250 GB). Liberar 15 GB"
            " elevó el espacio libre a 16,00% (+6,00 p. p.), aunque por el"
            " tamaño del disco el cambio porcentual del ocupado fue moderado."
        ),
    },
    {
        "participante": "Acuña Ponce Stward Francisco",
        "aplicador": "Acuña Ponce Stward Francisco",
        "fecha": "18/11/2026",
        "dispositivo": "Nube — Google Drive (15 GB)",
        "pretest_gb": 15.01,
        "postest_gb": 13.19,
        "variacion_texto": "-1,82 GB (-12,13%)",
        "pct_reduccion_ocupado": 12.13,
        "gb_liberado": 1.82,
        "gb_local": 0.00,
        "gb_nube": 1.82,
        "co2_anual_kg": 0.3813,
        "libre_ini_pct": 0.00,
        "libre_fin_pct": 12.07,
        "pp_libre": 12.07,
        "apps_pre": "No registrado",
        "apps_post": "No registrado",
        "archivos_rango": "No registrado (no completó test)",
        "papelera": "No registrado (no completó test)",
        "analisis": (
            "Registrado mediante capturas de Google Drive. Pasó de 15,01 GB"
            " (100,07%, cuota excedida en 0,01 GB) a 13,19 GB (87,93%),"
            " liberando 1,82 GB en la nube (−12,13%) y logrando 1,81 GB"
            " libres."
        ),
        "interviniente": (
            "Tenía 0,00% de espacio libre inicial (cuenta al límite de 15 GB)."
            " Esa saturación generó urgencia inmediata y permitió ganar"
            " +12,07 p. p. de espacio libre, aunque el uso siguió en 87,93%."
        ),
    },
    {
        "participante": "Ventura Ávila Jaime Fabrizio",
        "aplicador": "Valverde Poclin Kevin Ariel",
        "fecha": "20/11/2026",
        "dispositivo": "Celular (256 GB) y Google One (400 GB)",
        "pretest_gb": 124.90,
        "postest_gb": 116.40,
        "variacion_texto": "-8,5 GB (-6,81% celular; -1,07 GB nube)",
        "pct_reduccion_ocupado": 6.81,
        "gb_liberado": 9.57,
        "gb_local": 8.50,
        "gb_nube": 1.07,
        "co2_anual_kg": 0.2514,
        "libre_ini_pct": 51.21,
        "libre_fin_pct": 54.53,
        "pp_libre": 3.32,
        "apps_pre": "5",
        "apps_post": "2",
        "archivos_rango": "Entre 50 y 200 → Entre 50 y 200",
        "papelera": "De archivos acumulados a Vacía (0)",
        "analisis": (
            "Liberó 8,50 GB en su celular (de 124,9 a 116,4 GB; −6,81%) y 1,07"
            " GB en Google One (de 10,38 a 9,31 GB en Google Fotos; −10,31%),"
            " sumando 9,57 GB. Apps/duplicados bajaron de 5 a 2 y la papelera"
            " quedó vacía."
        ),
        "interviniente": (
            "Contaba con amplio margen previo: 51,21% libre en el celular y"
            " 97,40% libre en Google One (400 GB). Aun así intervino ambos"
            " espacios con incrementos porcentuales leves (+3,32 p. p. en"
            " celular y +0,27 p. p. en nube)."
        ),
    },
    {
        "participante": "Infante Chinchay Víctor Yumar Bayrón",
        "aplicador": "Campos Gutiérrez Leonardo Stephan",
        "fecha": "20/11/2026",
        "dispositivo": "Nube — Google Drive (15 GB)",
        "pretest_gb": 9.45,
        "postest_gb": 5.90,
        "variacion_texto": "-3,55 GB (-37,57%)",
        "pct_reduccion_ocupado": 37.57,
        "gb_liberado": 3.55,
        "gb_local": 0.00,
        "gb_nube": 3.55,
        "co2_anual_kg": 0.7437,
        "libre_ini_pct": 37.00,
        "libre_fin_pct": 60.67,
        "pp_libre": 23.67,
        "apps_pre": "1",
        "apps_post": "0",
        "archivos_rango": "Entre 50 y 200 → Menos de 50",
        "papelera": "Ya estaba vacía (0)",
        "analisis": (
            "Redujo el uso de Google Drive de 9,45 GB (63,00%) a 5,90 GB"
            " (39,33%), liberando 3,55 GB (−37,57%, el mayor porcentaje de"
            " reducción). Además bajó de rango en archivos sin uso (a menos de"
            " 50) y redujo duplicados de 1 a 0."
        ),
        "interviniente": (
            "Partía con 37,00% libre (5,55 GB de 15 GB) y 63,00% ocupado. Al"
            " liberar 3,55 GB en una cuota de 15 GB, su espacio libre subió a"
            " 60,67% (+23,67 p. p.), el mayor salto de disponibilidad."
        ),
    },
    {
        "participante": "Izaguirre Gambini Leandro Jhossua",
        "aplicador": "Flores Chucuya Ricardo Santiago",
        "fecha": "20/11/2026",
        "dispositivo": "Nube — Google Drive (15 GB)",
        "pretest_gb": 11.50,
        "postest_gb": 9.36,
        "variacion_texto": "-2,14 GB (-18,61%)",
        "pct_reduccion_ocupado": 18.61,
        "gb_liberado": 2.14,
        "gb_local": 0.00,
        "gb_nube": 2.14,
        "co2_anual_kg": 0.4483,
        "libre_ini_pct": 23.33,
        "libre_fin_pct": 37.60,
        "pp_libre": 14.27,
        "apps_pre": "No registrado",
        "apps_post": "No registrado",
        "archivos_rango": "No registrado",
        "papelera": "No registrado",
        "analisis": (
            "Disminuyó su espacio ocupado en Google Drive de 11,50 GB (76,67%)"
            " a 9,36 GB (62,40%), liberando 2,14 GB en la nube (−18,61%) y"
            " subiendo de 3,50 GB a 5,64 GB libres."
        ),
        "interviniente": (
            "Tenía 23,33% libre al inicio (menos de una cuarta parte de 15"
            " GB). La limpieza de 2,14 GB elevó su espacio libre a 37,60%"
            " (+14,27 p. p.)."
        ),
    },
    {
        "participante": "Gonzales Mendoza Martin Fabrizzio",
        "aplicador": "Luna Ávila Luis Huberth",
        "fecha": "20/11/2026",
        "dispositivo": "Nube — Google Drive (15 GB)",
        "pretest_gb": 5.42,
        "postest_gb": 4.44,
        "variacion_texto": "-0,98 GB (-18,08%)",
        "pct_reduccion_ocupado": 18.08,
        "gb_liberado": 0.98,
        "gb_local": 0.00,
        "gb_nube": 0.98,
        "co2_anual_kg": 0.2053,
        "libre_ini_pct": 63.87,
        "libre_fin_pct": 70.40,
        "pp_libre": 6.53,
        "apps_pre": "No registrado",
        "apps_post": "No registrado",
        "archivos_rango": "No registrado (no completó test)",
        "papelera": "No registrado (no completó test)",
        "analisis": (
            "Registrado mediante capturas de Google Drive. Pasó de 5,42 GB"
            " (36,13%) a 4,44 GB (29,60%), liberando 0,98 GB en la nube"
            " (−18,08%) y generando 0,2053 kg CO₂e/año de reducción estimada."
        ),
        "interviniente": (
            "Partía con 63,87% libre (9,58 GB de 15 GB), un margen amplio."
            " Aun así logró una reducción relativa de 18,08%, mostrando que"
            " el impacto en nube pesa fuerte en el CO₂e estimado pese a"
            " liberar menos GB que en local."
        ),
    },
]

df_part = pd.DataFrame(participantes_data)

# KPIs principales del estudio
k1, k2, k3, k4 = st.columns(4)
with k1:
  st.metric(label="📋 Encuestados", value="53")
with k2:
  st.metric(label="👥 Participantes (Pre/Post)", value="6")
with k3:
  st.metric(
      label="📦 Espacio Liberado Total",
      value="33,06 GB",
      delta="Local: 23,50 GB | Nube: 9,56 GB",
      delta_color="off",
  )
with k4:
  st.metric(
      label="🌱 Reducción Anual Estimada",
      value="2,0780 kg CO₂e/año",
      delta="Prom.: 0,3463 kg/part.",
      delta_color="off",
  )

st.divider()

tab_cons, tab_indiv, tab_met = st.tabs([
    "📈 Consolidado del Grupo (n = 6)",
    "🧑‍🎓 Detalle por Participante",
    "⚖️ Variable Interviniente y Limitaciones",
])

# Pestaña 1: Consolidado y gráficos
with tab_cons:
  st.subheader("Tabla consolidada de los 6 participantes")
  df_tabla_mostrar = df_part[[
      "participante",
      "dispositivo",
      "pretest_gb",
      "postest_gb",
      "variacion_texto",
      "gb_liberado",
      "gb_local",
      "gb_nube",
      "co2_anual_kg",
  ]].rename(
      columns={
          "participante": "Participante",
          "dispositivo": "Dispositivo / Plataforma",
          "pretest_gb": "Pretest (GB)",
          "postest_gb": "Postest (GB)",
          "variacion_texto": "Variación",
          "gb_liberado": "Liberado (GB)",
          "gb_local": "Local (GB)",
          "gb_nube": "Nube (GB)",
          "co2_anual_kg": "Reducción (kg CO₂e/año)",
      }
  )

  st.dataframe(df_tabla_mostrar, use_container_width=True, hide_index=True)
  st.caption(
      "Nota: Los valores de pretest y postest corresponden al dispositivo"
      " principal evaluado en cada ficha (laptop, celular o nube), por lo que"
      " no se suman directamente entre sí. Consistencia del grupo: 6 de 6"
      " redujeron espacio ocupado (promedio de 5,51 GB por participante)."
  )

  st.subheader("Gráficos comparativos por participante")
  col_g1, col_g2 = st.columns(2)

  df_graf = df_part.copy()
  df_graf["nombre_corto"] = df_graf["participante"].apply(
      lambda n: f"{n.split()[0]} {n.split()[1]}"
  )

  with col_g1:
    with st.container(border=True):
      st.markdown("**Espacio liberado por participante (GB)**")
      chart_gb = (
          alt.Chart(df_graf)
          .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
          .encode(
              x=alt.X(
                  "nombre_corto:N",
                  sort="-y",
                  title="Participante",
                  axis=alt.Axis(labelAngle=-20),
              ),
              y=alt.Y("gb_liberado:Q", title="Espacio liberado (GB)"),
              color=alt.Color("dispositivo:N", title="Entorno"),
              tooltip=[
                  alt.Tooltip("participante:N", title="Participante"),
                  alt.Tooltip("gb_liberado:Q", title="Liberado (GB)", format=".2f"),
                  alt.Tooltip("gb_local:Q", title="Local (GB)", format=".2f"),
                  alt.Tooltip("gb_nube:Q", title="Nube (GB)", format=".2f"),
              ],
          )
          .properties(height=320)
      )
      st.altair_chart(chart_gb, use_container_width=True)

  with col_g2:
    with st.container(border=True):
      st.markdown("**Reducción anual estimada de CO₂e por participante (kg/año)**")
      chart_co2 = (
          alt.Chart(df_graf)
          .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
          .encode(
              x=alt.X(
                  "nombre_corto:N",
                  sort="-y",
                  title="Participante",
                  axis=alt.Axis(labelAngle=-20),
              ),
              y=alt.Y(
                  "co2_anual_kg:Q",
                  title="Reducción anual (kg CO₂e/año)",
              ),
              color=alt.Color(
                  "co2_anual_kg:Q",
                  title="kg CO₂e/año",
                  scale=alt.Scale(scheme="greens"),
              ),
              tooltip=[
                  alt.Tooltip("participante:N", title="Participante"),
                  alt.Tooltip(
                      "co2_anual_kg:Q",
                      title="Reducción (kg CO₂e/año)",
                      format=".4f",
                  ),
                  alt.Tooltip("gb_nube:Q", title="Nube liberada (GB)", format=".2f"),
              ],
          )
          .properties(height=320)
      )
      st.altair_chart(chart_co2, use_container_width=True)

  with st.container(border=True):
    st.markdown("**Aporte total por origen de almacenamiento (33,06 GB)**")
    df_origen = pd.DataFrame([
        {
            "Origen": "Almacenamiento Local",
            "GB Liberados": 23.50,
            "Factor (kg CO₂e/GB/año)": 0.0032,
            "CO₂e Estimado (kg/año)": round(23.50 * 0.0032, 4),
        },
        {
            "Origen": "Nube",
            "GB Liberados": 9.56,
            "Factor (kg CO₂e/GB/año)": 0.2095,
            "CO₂e Estimado (kg/año)": 2.0300,
        },
    ])
    c_o1, c_o2 = st.columns([1.3, 1])
    with c_o1:
      chart_orig = (
          alt.Chart(df_origen)
          .mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6)
          .encode(
              x=alt.X("Origen:N", title="Origen de datos"),
              y=alt.Y("GB Liberados:Q", title="Total liberado (GB)"),
              color=alt.Color("Origen:N", legend=None),
              tooltip=[
                  "Origen:N",
                  alt.Tooltip("GB Liberados:Q", format=".2f"),
                  alt.Tooltip("CO₂e Estimado (kg/año):Q", format=".4f"),
              ],
          )
          .properties(height=240)
      )
      st.altair_chart(chart_orig, use_container_width=True)
    with c_o2:
      st.write(
          "Aunque el almacenamiento local concentró **23,50 GB** (71,08% del"
          " total liberado), la **nube (9,56 GB)** aportó la mayor parte de"
          " la reducción anual estimada de **CO₂e** debido a su mayor factor"
          " de emisión por GB/año."
      )
      st.dataframe(df_origen, use_container_width=True, hide_index=True)

# Pestaña 2: Detalle por participante
with tab_indiv:
  st.subheader("Explorador individual de evaluaciones (Anexos C1 – C6)")
  nombres_lista = [p["participante"] for p in participantes_data]
  seleccion = st.selectbox("Selecciona un participante:", nombres_lista)

  p = next(
      item for item in participantes_data if item["participante"] == seleccion
  )

  with st.container(border=True):
    st.markdown(f"### {p['participante']}")
    st.caption(
        f"**Aplicador:** {p['aplicador']} · **Fecha:** {p['fecha']} ·"
        f" **Evaluado:** {p['dispositivo']}"
    )

    m1, m2, m3, m4 = st.columns(4)
    with m1:
      st.metric("Pretest ocupado", f"{p['pretest_gb']:.2f} GB")
    with m2:
      st.metric("Postest ocupado", f"{p['postest_gb']:.2f} GB")
    with m3:
      st.metric("Espacio liberado", f"{p['gb_liberado']:.2f} GB")
    with m4:
      st.metric(
          "Reducción CO₂e", f"{p['co2_anual_kg']:.4f} kg/año"
      )

    st.markdown("**Análisis pretest vs. postest:**")
    st.write(p["analisis"])

    st.markdown(
        "**Variable interviniente (Capacidad de almacenamiento disponible):**"
    )
    st.write(p["interviniente"])

    with st.expander("📋 Indicadores complementarios del registro"):
      st.markdown(
          f"* **Espacio libre (%):** de `{p['libre_ini_pct']:.2f}%` a"
          f" `{p['libre_fin_pct']:.2f}%` (`{p['pp_libre']:+.2f} p. p.`)"
      )
      st.markdown(
          "* **Apps / programas en desuso o duplicados:** antes:"
          f" `{p['apps_pre']}` → después: `{p['apps_post']}`"
      )
      st.markdown(
          "* **Archivos sin uso acumulados (rango):**"
          f" `{p['archivos_rango']}`"
      )
      st.markdown(f"* **Papelera:** `{p['papelera']}`")

# Pestaña 3: Variable interviniente y limitaciones
with tab_met:
  st.subheader("Variable interviniente: Capacidad de almacenamiento disponible")
  st.write(
      "Para analizar el espacio libre previo, el informe agrupa los **7"
      " registros de almacenamiento** evaluados (Ventura Ávila contó con dos:"
      " celular y nube de Google One) en dos grupos descriptivos: **poco"
      " espacio libre inicial (≤ 40%)** y **mucho espacio libre inicial (> 40%)**."
  )

  df_inter = pd.DataFrame([
      {
          "Grupo según espacio libre previo": (
              "Poco espacio libre inicial (≤ 40%; 4 registros)"
          ),
          "Espacio libre inicial prom. (%)": "17,58%",
          "Espacio libre final prom. (%)": "31,59%",
          "Aumento espacio libre (p. p.)": "+14,00",
          "Reducción del ocupado prom. (%)": "-18,75%",
          "Espacio liberado prom. (GB)": "5,63",
      },
      {
          "Grupo según espacio libre previo": (
              "Mucho espacio libre inicial (> 40%; 3 registros)"
          ),
          "Espacio libre inicial prom. (%)": "70,83%",
          "Espacio libre final prom. (%)": "74,20%",
          "Aumento espacio libre (p. p.)": "+3,37",
          "Reducción del ocupado prom. (%)": "-11,73%",
          "Espacio liberado prom. (GB)": "3,52",
      },
  ])
  st.dataframe(df_inter, use_container_width=True, hide_index=True)

  st.info(
      "💡 **Lectura del informe:** Quienes partían con menor porcentaje de"
      " espacio libre mostraron en promedio un mayor incremento en su"
      " disponibilidad relativa (+14,00 p. p. frente a +3,37 p. p.), aunque"
      " el comportamiento varía según el tamaño total del dispositivo o cuenta y"
      " no se midió motivación directamente."
  )

  st.subheader("Limitaciones y rigor metodológico")
  with st.container(border=True):
    st.markdown(
        "* **Diseño preexperimental de un solo grupo:** sin grupo control ni"
        " asignación aleatoria; muestra tendencias favorables asociadas a la"
        " intervención, pero no prueba causalidad estricta."
    )
    st.markdown(
        "* **Tamaño y heterogeneidad de la muestra:** `n = 6` participantes"
        " con dispositivos distintos (laptop, celular y nube) y capacidades"
        " entre `15 GB` y `400 GB`."
    )
    st.markdown(
        "* **Diferencias de registro y ventana de tiempo:** tres participantes"
        " completaron el test completo, dos fueron registrados con capturas y"
        " uno con datos reportados; en quienes completaron el test, la"
        " diferencia entre pretest y postest fue de entre 7 y 32 minutos"
        " (efecto inmediato)."
    )
    st.markdown(
        "* **Estimación de CO₂e y redondeos:** la reducción anual de"
        " $\\text{CO}_2\\text{e}$ es una estimación calculada por la"
        " interfaz, y los valores de capturas pueden tener leves diferencias"
        " por redondeo."
    )
