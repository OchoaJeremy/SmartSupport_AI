import html
from datetime import datetime

import altair as alt
import pandas as pd
import streamlit as st

from database import (
    init_db,
    create_ticket,
    list_tickets,
    update_ticket_status,
    get_stats,
)
from ai_engine import analyze_request
from automation import export_report


# -------------------------------------------------------------------
# Configuración
# -------------------------------------------------------------------
st.set_page_config(
    page_title="SmartSupport AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)
init_db()

NAV_ITEMS = [
    "Dashboard",
    "Nueva solicitud",
    "Solicitudes",
    "Reportes",
    "Automatizaciones",
    "Acerca del proyecto",
]

COLORS = {
    "purple": "#6D4AFF",
    "purple_dark": "#4F35C9",
    "ink": "#17172F",
    "muted": "#73758D",
    "line": "#E8E8F1",
    "surface": "#FFFFFF",
    "canvas": "#F7F7FC",
    "green": "#168653",
    "red": "#C93645",
    "orange": "#B86A12",
}


# -------------------------------------------------------------------
# Estilos globales
# -------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

    :root {
        --ss-ink: #17172F;
        --ss-muted: #73758D;
        --ss-purple: #6D4AFF;
        --ss-purple-dark: #4F35C9;
        --ss-line: #E8E8F1;
        --ss-surface: #FFFFFF;
        --ss-canvas: #F7F7FC;
    }

    html, body, [class*="css"], [data-testid="stAppViewContainer"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background: var(--ss-canvas);
        color: var(--ss-ink);
    }
    [data-testid="stHeader"] {
        background: rgba(247,247,252,.92);
    }
    .block-container {
        max-width: 1420px;
        padding-top: 2.1rem;
        padding-bottom: 3rem;
    }
    h1, h2, h3, h4 {
        font-family: 'Manrope', sans-serif !important;
        color: var(--ss-ink) !important;
        letter-spacing: -0.035em;
    }
    h1 { font-size: clamp(1.8rem, 3vw, 2.45rem) !important; font-weight: 800 !important; }
    h2 { font-size: 1.45rem !important; font-weight: 750 !important; }
    h3 { font-size: 1.12rem !important; font-weight: 750 !important; }
    p, label, .stMarkdown { color: var(--ss-ink); }
    [data-testid="stCaptionContainer"] p { color: var(--ss-muted) !important; }

    /* Mantener visible el encabezado para poder volver a desplegar el sidebar.
       Streamlit coloca aquí el control nativo de expandir/contraer. */
    [data-testid="stHeader"] {
        display: flex !important;
        visibility: visible !important;
        background: transparent !important;
        height: 2.75rem !important;
        z-index: 999990 !important;
    }

    [data-testid="stSidebarCollapsedControl"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
        pointer-events: auto !important;
        position: fixed !important;
        top: .65rem !important;
        left: .65rem !important;
        z-index: 999999 !important;
    }

    [data-testid="stSidebarCollapsedControl"] button {
        color: #FFFFFF !important;
        background: #30275D !important;
        border: 1px solid #51418C !important;
        border-radius: 9px !important;
        min-width: 2.25rem !important;
        min-height: 2.25rem !important;
        box-shadow: 0 3px 10px rgba(25, 24, 62, .18) !important;
    }

    [data-testid="stSidebarCollapsedControl"] button:hover {
        background: #493B82 !important;
        color: #FFFFFF !important;
    }

    /* No ocultar la barra de herramientas: Streamlit puede colocar allí
       el control nativo para volver a abrir el sidebar cuando está contraído. */
    [data-testid="stToolbar"] {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
        pointer-events: auto !important;
        z-index: 999999 !important;
    }

    /* Asegurar que el botón de expandir siga disponible con el sidebar cerrado. */
    [data-testid="stSidebarCollapsedControl"],
    [data-testid="stSidebarCollapsedControl"] button {
        display: flex !important;
        visibility: visible !important;
        opacity: 1 !important;
        pointer-events: auto !important;
    }

    [data-testid="stDecoration"] {
        display: none;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #19183E;
        border-right: 1px solid rgba(255,255,255,.06);
    }
    section[data-testid="stSidebar"] > div {
        padding-top: 1.5rem;
    }
    section[data-testid="stSidebar"] * {
        color: #F7F6FF;
    }
    .ss-brand {
        display: flex;
        align-items: center;
        gap: 10px;
        color: #FFFFFF;
        font-family: 'Manrope', sans-serif;
        font-size: 1.22rem;
        font-weight: 800;
        letter-spacing: -.04em;
        padding: .2rem .15rem .25rem;
    }
    .ss-brand-mark {
        width: 34px;
        height: 34px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        border-radius: 11px;
        color: white;
        background: linear-gradient(135deg, #9277FF, #6344E8);
        box-shadow: 0 6px 18px rgba(109,74,255,.28);
        font-size: 1.1rem;
    }
    .ss-sidebar-sub {
        color: #AAA8D2 !important;
        font-size: .82rem;
        margin: 0 0 1.6rem 2.85rem;
    }
    .ss-sidebar-note {
        margin-top: 2rem;
        padding: 1rem;
        border: 1px solid rgba(255,255,255,.12);
        background: rgba(255,255,255,.055);
        border-radius: 14px;
        color: #D8D6F1;
        font-size: .82rem;
        line-height: 1.55;
    }
    .ss-sidebar-note strong { color: #FFFFFF; }

    /* Inputs and buttons */
    [data-testid="stTextInput"] label,
    [data-testid="stTextArea"] label,
    [data-testid="stSelectbox"] label,
    [data-testid="stDateInput"] label {
        color: #34344F !important;
        font-size: .88rem !important;
        font-weight: 700 !important;
        margin-bottom: .35rem;
    }
    [data-testid="stTextInput"] input,
    [data-testid="stTextArea"] textarea,
    [data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        background: #FFFFFF !important;
        color: #24243D !important;
        border: 1px solid #DCDCE9 !important;
        border-radius: 11px !important;
    }
    [data-testid="stTextInput"] input:focus,
    [data-testid="stTextArea"] textarea:focus {
        border-color: var(--ss-purple) !important;
        box-shadow: 0 0 0 3px rgba(109,74,255,.12) !important;
    }
    [data-testid="stTextInput"] input::placeholder,
    [data-testid="stTextArea"] textarea::placeholder {
        color: #A0A0B2 !important;
    }
    .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
        border-radius: 11px !important;
        border: 1px solid transparent !important;
        background: linear-gradient(105deg, #795BFF, #5B3BDD) !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        min-height: 2.75rem;
        box-shadow: 0 6px 15px rgba(91,59,221,.16);
        transition: transform .15s ease, box-shadow .15s ease;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover {
        color: #FFFFFF !important;
        border-color: transparent !important;
        transform: translateY(-1px);
        box-shadow: 0 9px 20px rgba(91,59,221,.22);
    }
    .stButton > button:focus, .stFormSubmitButton > button:focus {
        box-shadow: 0 0 0 3px rgba(109,74,255,.18) !important;
    }
    [data-testid="stAlert"] { border-radius: 12px; }

    /* Custom UI */
    .ss-eyebrow {
        color: var(--ss-purple);
        font-size: .72rem;
        font-weight: 800;
        letter-spacing: .13em;
        text-transform: uppercase;
        margin-bottom: .45rem;
    }
    .ss-page-subtitle {
        color: var(--ss-muted);
        font-size: .98rem;
        margin-top: -.65rem;
        margin-bottom: 1.5rem;
    }
    .ss-card {
        background: #FFFFFF;
        border: 1px solid var(--ss-line);
        border-radius: 17px;
        padding: 1.15rem 1.25rem;
        box-shadow: 0 5px 20px rgba(28,27,70,.035);
    }
    .ss-card-title {
        color: #777891;
        font-size: .78rem;
        font-weight: 700;
        margin-bottom: .45rem;
    }
    .ss-card-value {
        color: var(--ss-ink);
        font-family: 'Manrope', sans-serif;
        font-size: 1.8rem;
        font-weight: 800;
        line-height: 1.2;
        letter-spacing: -.04em;
        overflow-wrap: anywhere;
    }
    .ss-card-foot {
        color: #8A8BA0;
        font-size: .77rem;
        margin-top: .45rem;
    }
    .ss-panel {
        background: #FFFFFF;
        border: 1px solid var(--ss-line);
        border-radius: 17px;
        padding: 1.2rem 1.25rem;
        box-shadow: 0 5px 20px rgba(28,27,70,.035);
        height: 100%;
    }
    .ss-panel-heading {
        font-family: 'Manrope', sans-serif;
        color: var(--ss-ink);
        font-size: 1.05rem;
        font-weight: 800;
        margin-bottom: .85rem;
    }
    .ss-form-shell {
        background: #FFFFFF;
        border: 1px solid var(--ss-line);
        border-radius: 18px;
        padding: 1.35rem 1.45rem .8rem;
        box-shadow: 0 8px 28px rgba(28,27,70,.045);
        margin-top: .4rem;
    }
    .ss-form-intro {
        display: flex;
        gap: 12px;
        align-items: flex-start;
        background: #F5F2FF;
        border: 1px solid #E9E2FF;
        border-radius: 13px;
        padding: .9rem 1rem;
        margin-bottom: 1rem;
    }
    .ss-form-intro-icon {
        background: #E8E0FF;
        color: #6745E8;
        width: 34px;
        height: 34px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 10px;
        flex-shrink: 0;
        font-size: 1rem;
    }
    .ss-form-intro strong { display: block; color: #34266E; font-size: .9rem; }
    .ss-form-intro span { color: #777294; font-size: .82rem; }
    .ss-priority {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        border-radius: 999px;
        padding: 6px 11px;
        font-size: .78rem;
        line-height: 1;
        font-weight: 800;
        letter-spacing: .035em;
        white-space: nowrap;
    }
    .ss-priority-high { background: #FDEBED; color: #B42332; border: 1px solid #F8D0D5; }
    .ss-priority-medium { background: #FFF3DF; color: #A45B08; border: 1px solid #F5DFB8; }
    .ss-priority-low { background: #E7F6EE; color: #18794E; border: 1px solid #CDEBD9; }
    .ss-priority-dot { width: 7px; height: 7px; border-radius: 50%; background: currentColor; }
    .ss-result-box {
        background: #FFFFFF;
        border: 1px solid var(--ss-line);
        border-left: 4px solid var(--ss-purple);
        border-radius: 13px;
        padding: 1rem 1.1rem;
        color: #34344F;
        line-height: 1.65;
    }
    .ss-summary-box {
        background: #F2F5FF;
        border: 1px solid #E3E9FF;
        border-radius: 12px;
        padding: .95rem 1rem;
        color: #40517C;
        line-height: 1.6;
    }
    .ss-empty {
        border: 1px dashed #D9D8E8;
        background: #FBFBFE;
        border-radius: 14px;
        padding: 1.5rem;
        text-align: center;
        color: #777891;
    }
    .ss-empty-icon { font-size: 1.6rem; margin-bottom: .35rem; }
    .ss-step {
        display: flex;
        gap: .8rem;
        padding: .8rem 0;
        border-bottom: 1px solid #F0EFF6;
    }
    .ss-step:last-child { border-bottom: 0; }
    .ss-step-number {
        width: 29px;
        height: 29px;
        border-radius: 9px;
        background: #F0ECFF;
        color: #6745E8;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: .78rem;
        font-weight: 800;
        flex-shrink: 0;
    }
    div[data-testid="stDataFrame"] {
        border: 1px solid var(--ss-line);
        border-radius: 13px;
        overflow: hidden;
    }
    hr { border-color: #EAEAF2 !important; }
    @media (max-width: 800px) {
        .block-container { padding-left: 1rem; padding-right: 1rem; }
        .ss-card-value { font-size: 1.45rem; }
        .ss-form-shell { padding: 1rem; }
    }


    /* Botones: texto blanco y mayor contraste */
    .stButton > button,
    .stFormSubmitButton > button,
    .stDownloadButton > button,
    [data-testid="stDownloadButton"] button {
        color: #FFFFFF !important;
        font-weight: 700 !important;
        font-size: 0.92rem !important;
        letter-spacing: 0.01em;
    }

    /* Forzar el color en los elementos internos */
    .stButton > button *,
    .stFormSubmitButton > button *,
    .stDownloadButton > button *,
    [data-testid="stDownloadButton"] button * {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }

    /* Hover */
    .stButton > button:hover,
    .stFormSubmitButton > button:hover,
    .stDownloadButton > button:hover {
        background: linear-gradient(105deg, #6845ED, #5030CE) !important;
        color: #FFFFFF !important;
    }

    
    /* SIDEBAR - NAVEGACIÓN CON BOTONES E ICONOS */
    [data-testid="stSidebar"] [class*="st-key-nav_"] {
        width: 100%;
    }

    [data-testid="stSidebar"] .stButton {
        width: 100%;
        margin: 0 0 5px 0;
    }

    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
        min-height: 43px;
        display: flex;
        align-items: center;
        justify-content: flex-start;
        gap: 11px;
        padding: 9px 12px !important;
        border-radius: 10px !important;
        text-align: left !important;
        box-shadow: none !important;
        transition: background .18s ease, border-color .18s ease !important;
    }

    [data-testid="stSidebar"] .stButton > button[kind="secondary"] {
        color: #D6D2E7 !important;
        background: transparent !important;
        border: 1px solid transparent !important;
    }

    [data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
        color: #FFFFFF !important;
        background: #28234C !important;
        border-color: #39335F !important;
        transform: none !important;
    }

    [data-testid="stSidebar"] .stButton > button[kind="primary"] {
        color: #FFFFFF !important;
        background: #30275D !important;
        border: 1px solid #51418C !important;
        font-weight: 700 !important;
        transform: none !important;
    }

    [data-testid="stSidebar"] .stButton > button p,
    [data-testid="stSidebar"] .stButton > button span {
        color: inherit !important;
        font-size: .9rem !important;
        font-weight: inherit !important;
    }

    [data-testid="stSidebar"] .stButton > button:focus {
        box-shadow: 0 0 0 2px rgba(145, 119, 255, .3) !important;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# -------------------------------------------------------------------
# Helpers de presentación
# -------------------------------------------------------------------
def safe(value):
    return html.escape(str(value if value is not None else ""))


def priority_badge(priority):
    value = str(priority or "Media").strip().lower()
    if value in ("alta", "high"):
        cls, label = "ss-priority-high", "ALTA"
    elif value in ("baja", "low"):
        cls, label = "ss-priority-low", "BAJA"
    else:
        cls, label = "ss-priority-medium", "MEDIA"
    return (
        f'<span class="ss-priority {cls}">'
        f'<span class="ss-priority-dot"></span>{label}</span>'
    )


def style_ticket_table(dataframe):
    """Aplica colores consistentes a prioridad y estado en las tablas."""
    styled = dataframe.style

    priority_styles = {
        "Alta": "background-color: #FDEBED; color: #B42332; font-weight: 700;",
        "Media": "background-color: #FFF3DF; color: #A45B08; font-weight: 700;",
        "Baja": "background-color: #E7F6EE; color: #18794E; font-weight: 700;",
    }
    status_styles = {
        "En proceso": "background-color: #EAF2FF; color: #2457A6; font-weight: 700;",
        "Resuelta": "background-color: #E7F6EE; color: #18794E; font-weight: 700;",
    }

    if "priority" in dataframe.columns:
        styled = styled.map(
            lambda value: priority_styles.get(str(value), ""),
            subset=["priority"],
        )
    if "status" in dataframe.columns:
        styled = styled.map(
            lambda value: status_styles.get(str(value), ""),
            subset=["status"],
        )
    return styled


def metric_card(label, value, foot=""):
    st.markdown(
        f"""
        <div class="ss-card">
            <div class="ss-card-title">{safe(label)}</div>
            <div class="ss-card-value">{safe(value)}</div>
            <div class="ss-card-foot">{safe(foot)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def page_header(title, subtitle, eyebrow="CENTRO DE OPERACIONES"):
    st.markdown(f'<div class="ss-eyebrow">{safe(eyebrow)}</div>', unsafe_allow_html=True)
    st.title(title)
    st.markdown(f'<div class="ss-page-subtitle">{safe(subtitle)}</div>', unsafe_allow_html=True)


def empty_state(message, icon="✦"):
    st.markdown(
        f"""
        <div class="ss-empty">
            <div class="ss-empty-icon">{safe(icon)}</div>
            <div>{safe(message)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_analysis_result(analysis, ticket_id):
    st.markdown(
        f"""
        <div style="display:flex;align-items:center;justify-content:space-between;
                    gap:12px;flex-wrap:wrap;margin:1.5rem 0 .8rem;">
            <div>
                <div class="ss-eyebrow">ANÁLISIS COMPLETADO</div>
                <div style="font-family:Manrope,sans-serif;font-size:1.35rem;
                            font-weight:800;color:#17172F;">Resultado de la solicitud</div>
            </div>
            <div style="background:#E8F7EF;color:#18794E;border:1px solid #CDEBD9;
                        border-radius:999px;padding:7px 12px;font-size:.78rem;font-weight:800;">
                ✓ SOLICITUD #{int(ticket_id)} REGISTRADA
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    category = safe(analysis.get("category", "Sin categoría"))
    priority = analysis.get("priority", "Media")
    source = "IA generativa" if analysis.get("source") == "openai" else "Modo demostración"

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            f'<div class="ss-card"><div class="ss-card-title">CATEGORÍA</div>'
            f'<div style="font-size:1.15rem;font-weight:800;color:#272344;">{category}</div>'
            f'<div class="ss-card-foot">Clasificación detectada</div></div>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f'<div class="ss-card"><div class="ss-card-title">PRIORIDAD</div>'
            f'<div style="margin-top:.55rem;">{priority_badge(priority)}</div>'
            f'<div class="ss-card-foot">Nivel de atención recomendado</div></div>',
            unsafe_allow_html=True,
        )
    with col3:
        mode_color = "#18794E" if analysis.get("source") == "openai" else "#8A5A13"
        mode_bg = "#E7F6EE" if analysis.get("source") == "openai" else "#FFF3DF"
        st.markdown(
            f'<div class="ss-card"><div class="ss-card-title">MOTOR DE ANÁLISIS</div>'
            f'<div style="font-size:1.05rem;font-weight:800;color:{mode_color};'
            f'margin-top:.35rem;">{safe(source)}</div>'
            f'<div class="ss-card-foot">Origen del resultado</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    st.markdown("**Resumen del problema**")
    st.markdown(
        f'<div class="ss-summary-box">{safe(analysis.get("summary", ""))}</div>',
        unsafe_allow_html=True,
    )
    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
    st.markdown("**Respuesta sugerida**")
    st.markdown(
        f"""
        <div class="ss-result-box">
            <div style="font-size:.76rem;font-weight:800;color:#6D4AFF;
                        letter-spacing:.08em;text-transform:uppercase;margin-bottom:.45rem;">
                ✦ RECOMENDACIÓN INTELIGENTE
            </div>
            {safe(analysis.get("suggested_reply", ""))}
        </div>
        """,
        unsafe_allow_html=True,
    )
    if analysis.get("source") != "openai":
        st.caption(
            "Se utilizó el modo demostración. Configura OPENAI_API_KEY para activar "
            "el análisis mediante el modelo de IA."
        )


# -------------------------------------------------------------------
# Navegación
# -------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        '<div class="ss-brand"><span class="ss-brand-mark">✦</span>SmartSupport AI</div>'
        '<div class="ss-sidebar-sub">Plataforma inteligente de soporte</div>',
        unsafe_allow_html=True,
    )
    # Navegación mediante botones reales (sin radio buttons).
    NAV_ICONS = {
        "Dashboard": ":material/dashboard:",
        "Nueva solicitud": ":material/add_circle:",
        "Solicitudes": ":material/inbox:",
        "Reportes": ":material/bar_chart:",
        "Automatizaciones": ":material/auto_awesome:",
        "Acerca del proyecto": ":material/info:",
    }

    if "main_navigation" not in st.session_state:
        st.session_state["main_navigation"] = "Dashboard"

    for nav_item in NAV_ITEMS:
        is_active = st.session_state["main_navigation"] == nav_item
        if st.button(
            nav_item,
            key=f"nav_{nav_item.lower().replace(' ', '_')}",
            icon=NAV_ICONS[nav_item],
            type="primary" if is_active else "secondary",
            use_container_width=True,
        ):
            st.session_state["main_navigation"] = nav_item
            st.rerun()

    page = st.session_state["main_navigation"]
    st.markdown("---")
    st.markdown(
        """
        <div class="ss-sidebar-note">
            <strong>✦ Asistencia inteligente</strong><br>
            Clasifica solicitudes, identifica prioridades y propone respuestas
            para agilizar la atención.
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div style="color:#9694BD;font-size:.72rem;margin:1.2rem .2rem 0;">'
        'SMARTSUPPORT AI · PROTOTIPO ACADÉMICO</div>',
        unsafe_allow_html=True,
    )


# -------------------------------------------------------------------
# Dashboard
# -------------------------------------------------------------------
if page == "Dashboard":
    page_header(
        "Resumen general",
        "Monitorea las solicitudes, identifica prioridades y revisa la actividad del servicio.",
    )
    stats = get_stats()

    metric_cols = st.columns(4)
    metric_data = [
        ("Solicitudes totales", stats.get("total", 0), "Volumen registrado"),
        ("Resueltas", stats.get("resolved", 0), "Casos completados"),
        ("En proceso", stats.get("open", 0), "Requieren seguimiento"),
        ("Prioridad alta", stats.get("high", 0), "Atención prioritaria"),
    ]
    for col, item in zip(metric_cols, metric_data):
        with col:
            metric_card(*item)

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
    left, right = st.columns([1.15, 1], gap="large")

    with left:
        st.markdown(
            '<div class="ss-panel-heading">Solicitudes por categoría</div>',
            unsafe_allow_html=True
        )
        categories = stats.get("by_category", [])
        if categories:
            category_df = pd.DataFrame(
                categories,
                columns=["Categoría", "Cantidad"]
            ).sort_values("Cantidad", ascending=True)

            # Cada categoría tiene un color propio para facilitar la lectura.
            category_colors = {
                "Acceso a la cuenta": "#7652ED",       # Morado
                "Información general": "#3985D8",     # Azul
                "Otros": "#8993A4",                   # Gris
                "Pagos y facturación": "#E5A13B",     # Naranja
                "Problema técnico": "#22A68A",        # Verde azulado
            }
            category_order = [
                "Acceso a la cuenta",
                "Información general",
                "Otros",
                "Pagos y facturación",
                "Problema técnico",
            ]
            # Mantiene un color neutro para cualquier categoría inesperada.
            category_df["Color"] = category_df["Categoría"].map(category_colors).fillna("#8993A4")

            category_chart = (
                alt.Chart(category_df)
                .mark_bar(cornerRadiusEnd=5, height=25)
                .encode(
                    x=alt.X(
                        "Cantidad:Q",
                        title=None,
                        axis=alt.Axis(
                            tickMinStep=1,
                            grid=True,
                            gridColor="#E8E8F1",
                            domain=False,
                            tickColor="#D9D9E5",
                            labelColor="#73758D",
                        ),
                    ),
                    y=alt.Y(
                        "Categoría:N",
                        title=None,
                        sort=alt.SortField(field="Cantidad", order="ascending"),
                        axis=alt.Axis(
                            labelColor="#62647A",
                            labelLimit=150,
                            domain=False,
                            ticks=False,
                        ),
                    ),
                    color=alt.Color(
                        "Categoría:N",
                        scale=alt.Scale(
                            domain=category_order,
                            range=[category_colors[name] for name in category_order],
                        ),
                        legend=None,
                    ),
                    tooltip=[
                        alt.Tooltip("Categoría:N", title="Categoría"),
                        alt.Tooltip("Cantidad:Q", title="Solicitudes", format="d"),
                    ],
                )
                .properties(height=270)
                .configure_view(strokeOpacity=0)
                .configure_axis(labelFont="DM Sans", titleFont="DM Sans")
            )
            st.altair_chart(category_chart, use_container_width=True)

        else:
            empty_state(
                "Todavía no hay datos para mostrar. Registra una solicitud para comenzar.",
                "▥"
            )

    with right:
        st.markdown(
            '<div class="ss-panel-heading">Actividad reciente</div>',
            unsafe_allow_html=True
        )
        recent = list_tickets(limit=6)
        if recent:
            recent_df = pd.DataFrame(recent)
            display_cols = [
                c for c in [
                    "id", "created_at", "category", "priority", "status"
                ] if c in recent_df.columns
            ]
            st.dataframe(
                style_ticket_table(recent_df[display_cols]),
                hide_index=True,
                use_container_width=True,
            )
        else:
            empty_state(
                "Las solicitudes recientes aparecerán aquí.",
                "◷"
            )

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
    st.caption("Consejo: registra una nueva solicitud para probar la clasificación inteligente.")


# -------------------------------------------------------------------
# Nueva solicitud
# -------------------------------------------------------------------
elif page == "Nueva solicitud":
    page_header(
        "Nueva solicitud",
        "Registra el caso y deja que SmartSupport AI analice su categoría, prioridad y posible respuesta.",
        "GESTIÓN DE ATENCIÓN",
    )

    st.markdown(
        """
        <div class="ss-form-intro">
            <div class="ss-form-intro-icon">✦</div>
            <div>
                <strong>Análisis asistido por inteligencia artificial</strong>
                <span>Describe el caso con el mayor detalle posible. Los campos marcados son necesarios para analizarlo.</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("new_ticket", clear_on_submit=False):
        customer = st.text_input("Nombre del solicitante", placeholder="Ej. María Pérez")
        subject = st.text_input("Asunto", placeholder="Ej. No puedo acceder a mi cuenta")
        message = st.text_area(
            "Descripción de la solicitud",
            height=165,
            placeholder="Describe qué ocurrió, desde cuándo sucede y qué solución necesitas...",
        )
        st.caption("La información se almacenará en el registro local del proyecto.")
        submitted = st.form_submit_button("✦  Analizar y registrar solicitud", use_container_width=True)

    if submitted:
        if not message.strip():
            st.error("Escribe una descripción antes de continuar.")
        else:
            with st.spinner("Analizando la solicitud y preparando una respuesta..."):
                analysis = analyze_request(message.strip())
                ticket_id = create_ticket(
                    customer.strip() or "Usuario",
                    subject.strip() or "Solicitud de soporte",
                    message.strip(),
                    analysis,
                )
            show_analysis_result(analysis, ticket_id)


# -------------------------------------------------------------------
# Solicitudes
# -------------------------------------------------------------------
elif page == "Solicitudes":
    page_header(
        "Solicitudes",
        "Consulta los casos registrados, busca información y actualiza su estado.",
        "GESTIÓN DE CASOS",
    )
    tickets = list_tickets(limit=500)
    if tickets:
        df = pd.DataFrame(tickets)
        search = st.text_input(
            "Buscar solicitudes",
            placeholder="Buscar por ID, asunto, solicitante o categoría...",
        )
        filtered = df.copy()
        if search:
            mask = filtered.astype(str).apply(
                lambda col: col.str.contains(search, case=False, na=False)
            ).any(axis=1)
            filtered = filtered[mask]

        st.caption(f"{len(filtered)} de {len(df)} solicitudes")
        display_cols = [
            c for c in [
                "id", "created_at", "customer", "subject",
                "category", "priority", "status", "summary"
            ] if c in filtered.columns
        ]
        st.dataframe(
            style_ticket_table(filtered[display_cols]),
            hide_index=True,
            use_container_width=True,
            column_config={
                "id": st.column_config.NumberColumn("ID", format="#%d"),
                "created_at": st.column_config.TextColumn("Fecha de creación"),
                "customer": st.column_config.TextColumn("Solicitante"),
                "subject": st.column_config.TextColumn("Asunto"),
                "category": st.column_config.TextColumn("Categoría"),
                "priority": st.column_config.TextColumn("Prioridad"),
                "status": st.column_config.TextColumn("Estado"),
                "summary": st.column_config.TextColumn("Resumen", width="large"),
            },
        )

        st.markdown("### Actualizar estado")
        ids = [int(x) for x in filtered["id"].tolist()] if "id" in filtered.columns else []
        if ids:
            col1, col2, col3 = st.columns([1, 1, 1.2])
            with col1:
                selected = st.selectbox("Solicitud", ids, format_func=lambda x: f"Solicitud #{x}")
            with col2:
                new_status = st.selectbox("Nuevo estado", ["En proceso", "Resuelta"])
            with col3:
                st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
                if st.button("Guardar cambios", use_container_width=True):
                    update_ticket_status(selected, new_status)
                    st.success(f"El estado de la solicitud #{selected} se actualizó.")
                    st.rerun()
        elif search:
            empty_state("No encontramos solicitudes que coincidan con tu búsqueda.", "⌕")
    else:
        empty_state("Aún no hay solicitudes registradas. Crea la primera para comenzar.", "✦")


# -------------------------------------------------------------------
# Reportes
# -------------------------------------------------------------------
elif page == "Reportes":
    page_header(
        "Reportes y métricas",
        "Visualiza el comportamiento de las solicitudes y exporta los registros para su análisis.",
        "ANÁLISIS DEL SERVICIO",
    )
    stats = get_stats()
    total = stats.get("total", 0)
    resolved = stats.get("resolved", 0)
    resolution_rate = (resolved / total * 100) if total else 0

    cols = st.columns(3)
    with cols[0]:
        metric_card("Total de solicitudes", total, "Registros acumulados")
    with cols[1]:
        metric_card("Tasa de resolución", f"{resolution_rate:.0f}%", "Solicitudes resueltas sobre el total")
    with cols[2]:
        metric_card("Prioridad alta", stats.get("high", 0), "Casos que requieren atención")

    tickets = list_tickets(limit=1000)
    if tickets:
        df = pd.DataFrame(tickets)
        st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
        left, right = st.columns([1, 1], gap="large")
        with left:
            st.markdown("### Distribución por prioridad")
            if "priority" in df.columns:
                priority_order = ["Alta", "Media", "Baja"]
                priority_colors = {
                    "Alta": "#D64550",   # Rojo: requiere atención inmediata
                    "Media": "#E5A13B",  # Ámbar: seguimiento
                    "Baja": "#22A06B",   # Verde: menor urgencia
                }
                priority_counts = df["priority"].value_counts()
                priority_data = pd.DataFrame({
                    "Prioridad": priority_counts.index.astype(str),
                    "Cantidad": priority_counts.values,
                })
                visible_priorities = [p for p in priority_order if p in priority_data["Prioridad"].tolist()]
                priority_chart = (
                    alt.Chart(priority_data)
                    .mark_bar(width=54)
                    .encode(
                        x=alt.X(
                            "Prioridad:N", title=None,
                            sort=priority_order,
                            axis=alt.Axis(labelAngle=0, labelColor="#62647A", domain=False, ticks=False),
                        ),
                        y=alt.Y(
                            "Cantidad:Q", title=None,
                            axis=alt.Axis(tickMinStep=1, grid=True, gridColor="#E8E8F1", domain=False, labelColor="#73758D"),
                        ),
                        color=alt.Color(
                            "Prioridad:N",
                            scale=alt.Scale(domain=priority_order, range=[priority_colors[p] for p in priority_order]),
                            legend=None,
                        ),
                        tooltip=[
                            alt.Tooltip("Prioridad:N", title="Prioridad"),
                            alt.Tooltip("Cantidad:Q", title="Solicitudes", format="d"),
                        ],
                    )
                    .properties(height=260)
                    .configure_view(strokeOpacity=0)
                    .configure_axis(labelFont="DM Sans", titleFont="DM Sans")
                )
                st.altair_chart(priority_chart, use_container_width=True)
        with right:
            st.markdown("### Estado de las solicitudes")
            if "status" in df.columns:
                status_order = ["En proceso", "Resuelta"]
                status_colors = {
                    "En proceso": "#3985D8",  # Azul: trabajo pendiente
                    "Resuelta": "#22A06B",    # Verde: completada
                }
                status_counts = df["status"].value_counts()
                status_data = pd.DataFrame({
                    "Estado": status_counts.index.astype(str),
                    "Cantidad": status_counts.values,
                })
                status_chart = (
                    alt.Chart(status_data)
                    .mark_bar(width=64)
                    .encode(
                        x=alt.X(
                            "Estado:N", title=None,
                            sort=status_order,
                            axis=alt.Axis(labelAngle=0, labelColor="#62647A", domain=False, ticks=False),
                        ),
                        y=alt.Y(
                            "Cantidad:Q", title=None,
                            axis=alt.Axis(tickMinStep=1, grid=True, gridColor="#E8E8F1", domain=False, labelColor="#73758D"),
                        ),
                        color=alt.Color(
                            "Estado:N",
                            scale=alt.Scale(domain=status_order, range=[status_colors[s] for s in status_order]),
                            legend=None,
                        ),
                        tooltip=[
                            alt.Tooltip("Estado:N", title="Estado"),
                            alt.Tooltip("Cantidad:Q", title="Solicitudes", format="d"),
                        ],
                    )
                    .properties(height=260)
                    .configure_view(strokeOpacity=0)
                    .configure_axis(labelFont="DM Sans", titleFont="DM Sans")
                )
                st.altair_chart(status_chart, use_container_width=True)

        st.markdown("### Detalle de registros")
        st.dataframe(
            style_ticket_table(df),
            hide_index=True,
            use_container_width=True,
        )
        csv_bytes = export_report(tickets)
        st.download_button(
            "↓  Descargar reporte CSV",
            data=csv_bytes,
            file_name=f"smartsupport_reporte_{datetime.now():%Y%m%d_%H%M}.csv",
            mime="text/csv",
        )
    else:
        empty_state("Los reportes estarán disponibles cuando registres solicitudes.", "▤")


# -------------------------------------------------------------------
# Automatizaciones
# -------------------------------------------------------------------
elif page == "Automatizaciones":
    page_header(
        "Automatizaciones",
        "Flujos que reducen tareas manuales y mantienen organizada la operación de soporte.",
        "OPERACIÓN INTELIGENTE",
    )
    steps = [
        ("01", "Clasificación inteligente", "Cada solicitud nueva se analiza para sugerir una categoría, nivel de prioridad y respuesta."),
        ("02", "Registro automático", "El análisis se almacena en SQLite y queda disponible para consulta desde el dashboard."),
        ("03", "Reportes exportables", "Los registros pueden descargarse en formato CSV para seguimiento y análisis."),
        ("04", "Validación continua", "GitHub Actions permite ejecutar pruebas automatizadas al enviar cambios al repositorio."),
    ]
    for number, title, description in steps:
        st.markdown(
            f"""
            <div class="ss-card" style="display:flex;gap:14px;align-items:flex-start;margin-bottom:12px;">
                <div class="ss-step-number">{number}</div>
                <div>
                    <div style="font-weight:800;color:#24243D;margin-bottom:4px;">{safe(title)}</div>
                    <div style="font-size:.88rem;color:#777891;line-height:1.55;">{safe(description)}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.info(
        "En esta versión académica, las automatizaciones se ejecutan al registrar solicitudes, "
        "exportar reportes o actualizar el repositorio."
    )


# -------------------------------------------------------------------
# Acerca del proyecto
# -------------------------------------------------------------------
else:
    page_header(
        "Acerca de SmartSupport AI",
        "Una propuesta académica para mejorar la gestión y priorización de solicitudes de atención.",
        "EL PROYECTO",
    )
    st.markdown(
        """
        <div class="ss-card" style="margin-bottom:14px;">
            <div class="ss-eyebrow">PROPÓSITO</div>
            <div style="font-family:Manrope,sans-serif;font-size:1.25rem;font-weight:800;color:#242344;margin-bottom:.55rem;">
                Atención más clara, ágil e inteligente.
            </div>
            <div style="color:#73758D;line-height:1.7;">
                SmartSupport AI es un prototipo de gestión inteligente de solicitudes.
                Busca apoyar al equipo de atención mediante análisis asistido por IA,
                almacenamiento estructurado, reportes y prácticas básicas de DevOps.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown("### Problema")
        st.write(
            "La clasificación manual de solicitudes puede generar demoras, criterios "
            "inconsistentes y dificultades para identificar los casos que requieren atención prioritaria."
        )
        st.markdown("### Objetivo")
        st.write(
            "Desarrollar una aplicación que apoye al equipo de atención mediante análisis "
            "de mensajes, priorización, respuestas sugeridas y seguimiento de casos."
        )
    with right:
        st.markdown("### Tecnologías")
        techs = ["Python", "Streamlit", "API de OpenAI", "SQLite", "Docker", "GitHub Actions"]
        st.markdown(
            " ".join(
                f'<span style="display:inline-block;background:#F0ECFF;color:#5B42C2;'
                f'border:1px solid #E3DCFF;border-radius:999px;padding:7px 11px;'
                f'margin:0 5px 8px 0;font-size:.82rem;font-weight:700;">{safe(t)}</span>'
                for t in techs
            ),
            unsafe_allow_html=True,
        )
        st.markdown("### Alcance")
        st.write(
            "Prototipo demostrativo. Las recomendaciones generadas por IA deben ser "
            "revisadas por una persona antes de comunicarse al solicitante."
        )
    st.caption(
        "Proyecto académico · Diseño e Implementación de una Solución Automatizada "
        "con Integración de Tecnologías Emergentes"
    )
