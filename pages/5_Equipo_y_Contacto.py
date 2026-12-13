import glob
import os
import streamlit as st

st.set_page_config(
    page_title="Equipo y Contacto | Digital Cleanup Day UNS",
    page_icon="👥",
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
  st.caption("CRÉDITOS, EVIDENCIAS, REFERENCIAS Y CONTACTO · UNS")
  st.title("👥 Equipo, Galería de la Jornada, Referencias y Contacto")
  st.markdown(
      "Escuela Académica Profesional de Ingeniería de Sistemas e Informática —"
      " **Universidad Nacional del Santa (UNS)**."
  )

st.divider()

# 1. Fotos de la jornada
st.subheader("📸 Fotos de la jornada")
st.write(
    "Registros fotográficos de la aplicación de instrumentos y ejecución de la"
    " campaña **Digital Cleanup Day** en la UNS."
)

fotos_jornada = []
for carpeta in ["jornada", "fotos_jornada", "evidencias", "."]:
  if carpeta == ".":
    for pat in ["jornada*.*", "evidencia*.*", "registro*.*"]:
      for ruta in sorted(glob.glob(pat)):
        if os.path.splitext(ruta)[1].lower() in [
            ".png",
            ".jpg",
            ".jpeg",
            ".webp",
        ]:
          if ruta not in fotos_jornada:
            fotos_jornada.append(ruta)
  elif os.path.isdir(carpeta):
    for ruta in sorted(glob.glob(os.path.join(carpeta, "*"))):
      if os.path.splitext(ruta)[1].lower() in [
          ".png",
          ".jpg",
          ".jpeg",
          ".webp",
      ]:
        if ruta not in fotos_jornada:
          fotos_jornada.append(ruta)

if fotos_jornada:
  cols_f = st.columns(2)
  for idx, ruta_img in enumerate(fotos_jornada):
    with cols_f[idx % 2]:
      with st.container(border=True):
        st.image(
            ruta_img,
            caption=f"Registro {idx + 1} — {os.path.basename(ruta_img)}",
            use_container_width=True,
        )
else:
  with st.container(border=True):
    st.info(
        "💡 Guarda tus 4 fotos en formato `.jpg` o `.jpeg` dentro de una"
        " carpeta llamada **`jornada`** en la raíz del proyecto para que"
        " aparezcan aquí automáticamente."
    )

st.divider()

# 2. Integrantes del equipo
st.subheader("🎓 Integrantes del equipo")
st.write(
    "Estudiantes de Ingeniería de Sistemas e Informática — **Universidad"
    " Nacional del Santa**."
)

integrantes = [
    {
        "nombre": "Acuña Ponce Stward Francisco",
        "correo": "stward210109@gmail.com",
        "telefono": "934827824",
        "direccion": "P.J. 3 de octubre, Mz.H, Lt.4",
    },
    {
        "nombre": "Campos Gutiérrez Leonardo Stephan",
        "correo": "leonardocg.200208@gmail.com",
        "telefono": "945359290",
        "direccion": "Carlos García Ronceros Mz D Lt7",
    },
    {
        "nombre": "Cortez Velásquez Steven Joel",
        "correo": "cortezsteven947@gmail.com",
        "telefono": "952447975",
        "direccion": "Urb. Bruces Mz I Lt18",
    },
    {
        "nombre": "Flores Chucuya Ricardo",
        "correo": "ricardosantiagofloreschucuya@gmail.com",
        "telefono": "929764812",
        "direccion": "San Luis H-26 1 Etapa",
    },
    {
        "nombre": "Luna Avila Luis Huberth",
        "correo": "luislunaavila08@gmail.com",
        "telefono": "930640754",
        "direccion": "Las Brisas U'14 Etapa II",
    },
    {
        "nombre": "Molina Polo Ángel Gabriel",
        "correo": "gabrielmolip17@gmail.com",
        "telefono": "997959692",
        "direccion": "Unicreto Mz F3 LT 6",
    },
    {
        "nombre": "Valverde Poclin Kevin Ariel",
        "correo": "kvp1820@gmail.com",
        "telefono": "907974235",
        "direccion": "Jr. Santa Rosa Mz R1 Lt 20 - Chimbote",
    },
]

col_i1, col_i2 = st.columns(2)
for idx, persona in enumerate(integrantes):
  destino = col_i1 if idx % 2 == 0 else col_i2
  with destino:
    with st.container(border=True):
      st.markdown(f"**{persona['nombre']}**")
      st.markdown(f"✉️ **Correo:** `{persona['correo']}`")
      st.markdown(f"📞 **Teléfono:** {persona['telefono']}")
      st.markdown(f"📍 **Dirección:** {persona['direccion']}")

st.divider()

# 3. Referencias bibliográficas (APA 7)
st.subheader("📚 Referencias")

referencias_apa = [
    (
        "Agencia Internacional de la Energía. (2025). *Energy and AI*."
        " https://www.iea.org/reports/energy-and-ai"
    ),
    (
        "Baldé, C. P., Kuehr, R., Yamamoto, T., McDonald, R., D’Angelo, E.,"
        " Althaf, S., Bel, G., Deubzer, O., Fernandez-Cubillo, E., Forti, V.,"
        " Gray, V., Herat, S., Honda, S., Iattoni, G., Khetriwal, D. S., Luda"
        " di Cortemiglia, V., Lobuntsova, Y., Nnorom, I., Pralat, N., & Wagner,"
        " M. (2024). *The global e-waste monitor 2024*. International"
        " Telecommunication Union & United Nations Institute for Training and"
        " Research. https://ewastemonitor.info/the-global-e-waste-monitor-2024/"
    ),
    (
        "Bazán-Díaz, L., Uceda-Martos, P., & Vásquez-Ramírez, L. (2022)."
        " Emisión de CO₂ asociada al creciente uso del internet: desde el año"
        " 2016 al 2022. En *Proceedings of the 20th LACCEI International"
        " Multi-Conference for Engineering, Education, and Technology*."
        " https://www.laccei.org/LACCEI2022-BocaRaton/full_papers/FP108.pdf"
    ),
    (
        "Bozacı, İ., & Gökdeniz, İ. (2020). Development of a digital photo"
        " hoarding scale: Research with undergraduate students. *Management"
        " Science Letters*, 10(10), 2193–2200."
        " https://doi.org/10.5267/j.msl.2020.3.017"
    ),
    (
        "Bravo-Adasme, N., Cataldo, A., Acosta-Antognoni, H., Grandón, E.,"
        " Bravo, N., & Valdés, M. (2025). Lots of digital files? How digital"
        " hoarding is related to the academic performance of university"
        " students. *International Journal of Environmental Research and Public"
        " Health*, 22(8), Artículo 1186."
        " https://www.mdpi.com/1660-4601/22/8/1186"
    ),
    (
        "Cardozo Briceño, C. A., Gamarra Dieguez, E. M., & Lopez Martos, R. M."
        " (2025). Sistema de monitoreo energético para la estimación de huella"
        " de carbono digital. En *Proceedings of the 5th LACCEI International"
        " Multiconference on Entrepreneurship, Innovation and Regional"
        " Development (LEIRD 2025)*."
        " https://laccei.org/LEIRD2025-Cartagena/full_papers/Contribution_221_final_a.pdf"
    ),
    (
        "Cronbach, L. J. (1951). Coefficient alpha and the internal structure of"
        " tests. *Psychometrika*, 16(3), 297–334."
        " https://doi.org/10.1007/BF02310555"
    ),
    (
        "Hasan, R., & Burns, R. (2011). *The life and death of unwanted bits:"
        " Towards proactive waste data management in digital ecosystems*."
        " arXiv. https://doi.org/10.48550/arXiv.1106.6062"
    ),
    (
        "International Energy Agency. (2025). *Energy and AI*."
        " https://www.iea.org/reports/energy-and-ai"
    ),
    (
        "Let’s Do It World. (s. f.). *Digital Cleanup Day*."
        " https://www.digitalcleanupday.org/"
    ),
    (
        "Likert, R. (1932). A technique for the measurement of attitudes."
        " *Archives of Psychology*, 22(140), 1–55."
    ),
    (
        "Loock, H. (2025, 12 de marzo). Digital Cleanup Day 2025. *IT Center"
        " Blog, RWTH Aachen University*. https://blog.rwth-aachen.de/itc/?p=21670"
    ),
    (
        "Neave, N., Briggs, P., McKellar, K., & Sillence, E. (2019). Digital"
        " hoarding behaviours: Measurement and evaluation. *Computers in Human"
        " Behavior*, 96, 72–77. https://doi.org/10.1016/j.chb.2019.01.037"
    ),
    (
        "Sillence, E., Dawson, J. A., McKellar, K., & Neave, N. (2023). How do"
        " students use digital technology to manage their university-based"
        " data: Strategies, accumulation difficulties and feelings of overload?"
        " *Behaviour & Information Technology*, 42(14), 2442–2451."
        " https://researchportal.northumbria.ac.uk/en/publications/how-do-students-use-digital-technology-to-manage-their-university/"
    ),
    (
        "Solba, H. (2026, 8 de mayo). Digital Cleanup Day 2026 results"
        " announced: 2.3 million gigabytes of data removed. *Digital Cleanup"
        " Day*."
        " https://www.digitalcleanupday.org/blog/digital-cleanup-day-2026-results-announced-23-million-gigabytes-of-data-removed"
    ),
    (
        "Tampere University. (2025, 11 de marzo). *Clean up your digital waste -"
        " take part in the international Digital Cleanup Day campaign!*"
        " https://www.tuni.fi/en/clean-your-digital-waste-take-part-international-digital-cleanup-day-campaign-0"
    ),
    (
        "United Nations. (s. f.). *Goal 12: Responsible consumption and"
        " production*. https://sdgs.un.org/goals/goal12"
    ),
    (
        "Universidad Nacional del Santa. (s. f.). *Escuela Profesional de"
        " Ingeniería de Sistemas e Informática*."
        " https://pure.uns.edu.pe/es/organisations/escuela-profesional-de-ingenier%C3%ADa-de-sistemas-e-inform%C3%A1tica/"
    ),
    (
        "Zaremohzzabieh, Z., Abdullah, H., Ahrari, S., Abdullah, R., & Md Nor,"
        " S. M. (2024). Exploration of vulnerability factors of digital"
        " hoarding behavior among university students and the moderating role"
        " of maladaptive perfectionism. *Digital Health*, 10, Article"
        " 20552076241226962. https://pmc.ncbi.nlm.nih.gov/articles/PMC10829496/"
    ),
]

with st.container(border=True):
  for ref in referencias_apa:
    st.markdown(f"* {ref}")

st.divider()

# 4. Contacto
st.subheader("✉️ Contacto")
with st.container(border=True):
  st.markdown("**Universidad Nacional del Santa (UNS)**")
  st.write(
      "Escuela Académica Profesional de Ingeniería de Sistemas e Informática"
      " — Nuevo Chimbote, Áncash, Perú."
  )
  st.markdown(
      "**Correo de coordinación:** `cortezsteven947@gmail.com` · **Teléfono:**"
      " `952447975`"
  )

  with st.form("form_contacto_final"):
    col_c1, col_c2 = st.columns(2)
    with col_c1:
      nombre_c = st.text_input("Tu nombre")
    with col_c2:
      correo_c = st.text_input("Tu correo")
    mensaje_c = st.text_area(
        "Mensaje, comentario o consulta sobre el proyecto", height=95
    )
    enviar_c = st.form_submit_button(
        "📨 Enviar mensaje", type="primary", use_container_width=True
    )

  if enviar_c:
    if mensaje_c.strip():
      st.success(
          "¡Gracias por escribir! Tu mensaje quedó registrado en esta sesión"
          " para el equipo del proyecto."
      )
    else:
      st.warning("Por favor escribe un mensaje antes de enviar.")
