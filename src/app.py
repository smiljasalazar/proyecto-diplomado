# -*- coding: utf-8 -*-
"""
ACIE - Asistente Clínico Inteligente y Explicable
Clinical Intelligent and Explainable Assistant

Streamlit Web Interface for Clinical Triage Model
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from utils.triaje_model import (
    load_model,
    classify_message,
    classify_batch,
    format_result_for_display,
    get_confidence_color,
    DEFAULT_LABELS_ES,
    DEFAULT_LABELS_EN,
    EXAMPLE_MESSAGES_ES,
    EXAMPLE_MESSAGES_EN
)

# Page configuration
st.set_page_config(
    page_title="ACIE - Clinical Assistant",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sprint-header {
        background: linear-gradient(90deg, #1f77b4, #17becf);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .confidence-high {
        color: #28a745;
        font-weight: bold;
    }
    .confidence-medium {
        color: #ffc107;
        font-weight: bold;
    }
    .confidence-low {
        color: #dc3545;
        font-weight: bold;
    }
    .result-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
    .example-button {
        margin: 0.25rem;
    }
</style>
""", unsafe_allow_html=True)

# Translations dictionary
TRANSLATIONS = {
    "es": {
        "title": "🏥 ACIE - Asistente Clínico Inteligente y Explicable",
        "subtitle": "Sistema de Triaje de Mensajes de Pacientes usando IA",
        "language": "Idioma",
        "sprint_nav": "📋 Navegación de Sprints",
        "sprint_1": "Sprint 1: Triaje Zero-Shot",
        "sprint_2": "Sprint 2: NER y Estructuración",
        "sprint_3": "Sprint 3: Generador SOAP",
        "sprint_4": "Sprint 4: RAG sobre Guías Clínicas",
        "documentation": "📚 Documentación y Ayuda",
        "message_input": "Mensaje del Paciente",
        "message_placeholder": "Ingrese el mensaje del paciente aquí...",
        "labels_section": "🏷️ Categorías de Triaje (Editables)",
        "add_label": "Agregar nueva categoría",
        "new_label_placeholder": "Nueva categoría...",
        "reset_labels": "Restablecer categorías por defecto",
        "threshold": "Umbral de Confianza",
        "threshold_help": "Clasificaciones con confianza menor a este valor serán marcadas como de baja confianza",
        "classify_button": "🔍 Clasificar Mensaje",
        "examples_section": "💡 Ejemplos Rápidos",
        "results_section": "📊 Resultados de Clasificación",
        "top_prediction": "Predicción Principal",
        "confidence": "Confianza",
        "all_scores": "Todas las Puntuaciones",
        "warning_low_confidence": "⚠️ Advertencia: La confianza está por debajo del umbral establecido",
        "error_empty_message": "⚠️ Por favor ingrese un mensaje para clasificar",
        "error_min_labels": "⚠️ Se necesitan al menos 2 categorías para la clasificación",
        "model_loading": "Cargando modelo mDeBERTa...",
        "coming_soon": "🚧 Próximamente",
        "coming_soon_desc": "Este módulo estará disponible en futuras versiones",
        "doc_title": "📖 Documentación del Sistema de Triaje",
        "doc_what_is": "¿Qué es el Triaje Zero-Shot?",
        "doc_what_is_content": """
El triaje zero-shot es una técnica de IA que permite clasificar mensajes de pacientes sin necesidad de entrenamiento previo específico. Utiliza el modelo **mDeBERTa-v3** entrenado en múltiples idiomas para entender el contexto y la urgencia de los mensajes.
        """,
        "doc_how_to": "¿Cómo usar el sistema?",
        "doc_how_to_content": """
1. **Escriba o seleccione** un mensaje del paciente
2. **Personalice las categorías** de triaje según sus necesidades (o use las predeterminadas)
3. **Ajuste el umbral** de confianza según su caso de uso
4. **Clasifique** y revise los resultados con puntuaciones de confianza
        """,
        "doc_interpret": "Interpretación de Resultados",
        "doc_interpret_content": """
- **Verde (≥ 0.7)**: Alta confianza - el modelo está muy seguro de la clasificación
- **Amarillo (0.4-0.7)**: Confianza media - revisar con criterio clínico
- **Rojo (< 0.4)**: Baja confianza - se recomienda revisión manual
        """,
        "doc_ethics": "⚠️ Consideraciones Éticas",
        "doc_ethics_content": """
- Este sistema usa **datos simulados** únicamente para fines educativos
- **NO usar con datos reales** de pacientes sin la debida autorización y medidas de privacidad
- El sistema es una **herramienta de apoyo**, no un sustituto del juicio clínico profesional
- Siempre validar las clasificaciones con criterio médico experto
        """,
        "batch_mode": "Modo Lote (múltiples mensajes)",
        "batch_placeholder": "Ingrese un mensaje por línea...",
        "classify_batch": "Clasificar Lote"
    },
    "en": {
        "title": "🏥 ACIE - Clinical Intelligent and Explainable Assistant",
        "subtitle": "Patient Message Triage System using AI",
        "language": "Language",
        "sprint_nav": "📋 Sprint Navigation",
        "sprint_1": "Sprint 1: Zero-Shot Triage",
        "sprint_2": "Sprint 2: NER and Structuring",
        "sprint_3": "Sprint 3: SOAP Generator",
        "sprint_4": "Sprint 4: RAG over Clinical Guidelines",
        "documentation": "📚 Documentation and Help",
        "message_input": "Patient Message",
        "message_placeholder": "Enter patient message here...",
        "labels_section": "🏷️ Triage Categories (Editable)",
        "add_label": "Add new category",
        "new_label_placeholder": "New category...",
        "reset_labels": "Reset to default categories",
        "threshold": "Confidence Threshold",
        "threshold_help": "Classifications with confidence below this value will be marked as low confidence",
        "classify_button": "🔍 Classify Message",
        "examples_section": "💡 Quick Examples",
        "results_section": "📊 Classification Results",
        "top_prediction": "Top Prediction",
        "confidence": "Confidence",
        "all_scores": "All Scores",
        "warning_low_confidence": "⚠️ Warning: Confidence is below the set threshold",
        "error_empty_message": "⚠️ Please enter a message to classify",
        "error_min_labels": "⚠️ At least 2 categories are needed for classification",
        "model_loading": "Loading mDeBERTa model...",
        "coming_soon": "🚧 Coming Soon",
        "coming_soon_desc": "This module will be available in future versions",
        "doc_title": "📖 Triage System Documentation",
        "doc_what_is": "What is Zero-Shot Triage?",
        "doc_what_is_content": """
Zero-shot triage is an AI technique that allows classifying patient messages without prior specific training. It uses the **mDeBERTa-v3** model trained in multiple languages to understand the context and urgency of messages.
        """,
        "doc_how_to": "How to use the system?",
        "doc_how_to_content": """
1. **Write or select** a patient message
2. **Customize triage categories** according to your needs (or use defaults)
3. **Adjust the confidence threshold** according to your use case
4. **Classify** and review results with confidence scores
        """,
        "doc_interpret": "Result Interpretation",
        "doc_interpret_content": """
- **Green (≥ 0.7)**: High confidence - the model is very certain of the classification
- **Yellow (0.4-0.7)**: Medium confidence - review with clinical judgment
- **Red (< 0.4)**: Low confidence - manual review recommended
        """,
        "doc_ethics": "⚠️ Ethical Considerations",
        "doc_ethics_content": """
- This system uses **simulated data** for educational purposes only
- **DO NOT use with real patient data** without proper authorization and privacy measures
- The system is a **support tool**, not a substitute for professional clinical judgment
- Always validate classifications with expert medical criteria
        """,
        "batch_mode": "Batch Mode (multiple messages)",
        "batch_placeholder": "Enter one message per line...",
        "classify_batch": "Classify Batch"
    }
}

# Initialize session state
if "language" not in st.session_state:
    st.session_state.language = "es"
if "labels" not in st.session_state:
    st.session_state.labels = DEFAULT_LABELS_ES.copy()
if "current_sprint" not in st.session_state:
    st.session_state.current_sprint = "sprint_1"

# Get translations
def t(key):
    """Get translation for current language"""
    return TRANSLATIONS[st.session_state.language].get(key, key)

# Sidebar
with st.sidebar:
    st.markdown(f"### {t('sprint_nav')}")
    
    # Language selector
    lang_option = st.selectbox(
        t("language"),
        options=["Español", "English"],
        index=0 if st.session_state.language == "es" else 1
    )
    
    if lang_option == "Español" and st.session_state.language != "es":
        st.session_state.language = "es"
        st.session_state.labels = DEFAULT_LABELS_ES.copy()
        st.rerun()
    elif lang_option == "English" and st.session_state.language != "en":
        st.session_state.language = "en"
        st.session_state.labels = DEFAULT_LABELS_EN.copy()
        st.rerun()
    
    st.markdown("---")
    
    # Sprint navigation
    if st.button(f"🏥 {t('sprint_1')}", use_container_width=True):
        st.session_state.current_sprint = "sprint_1"
    
    if st.button(f"📝 {t('sprint_2')}", use_container_width=True):
        st.session_state.current_sprint = "sprint_2"
    
    if st.button(f"📋 {t('sprint_3')}", use_container_width=True):
        st.session_state.current_sprint = "sprint_3"
    
    if st.button(f"🔍 {t('sprint_4')}", use_container_width=True):
        st.session_state.current_sprint = "sprint_4"
    
    st.markdown("---")
    
    if st.button(f"{t('documentation')}", use_container_width=True):
        st.session_state.current_sprint = "documentation"

# Main content
st.markdown(f'<div class="main-header">{t("title")}</div>', unsafe_allow_html=True)
st.markdown(f'<p style="text-align: center; font-size: 1.2rem; color: #666;">{t("subtitle")}</p>', unsafe_allow_html=True)
st.markdown("---")

# SPRINT 1: TRIAJE
if st.session_state.current_sprint == "sprint_1":
    st.markdown(f'<div class="sprint-header"><h2>🏥 {t("sprint_1")}</h2></div>', unsafe_allow_html=True)
    
    # Load model
    with st.spinner(t("model_loading")):
        model = load_model()
    
    if model is None:
        st.error("Error loading model. Please check your internet connection.")
        st.stop()
    
    # Create two columns for better layout
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Message input
        st.markdown(f"### {t('message_input')}")
        message = st.text_area(
            t("message_input"),
            height=150,
            placeholder=t("message_placeholder"),
            label_visibility="collapsed"
        )
        
        # Examples section
        st.markdown(f"### {t('examples_section')}")
        examples = EXAMPLE_MESSAGES_ES if st.session_state.language == "es" else EXAMPLE_MESSAGES_EN
        
        cols = st.columns(2)
        for idx, example in enumerate(examples):
            with cols[idx % 2]:
                if st.button(f"📝 {example[:50]}...", key=f"example_{idx}", use_container_width=True):
                    message = example
                    st.rerun()
    
    with col2:
        # Labels management
        st.markdown(f"### {t('labels_section')}")
        
        # Display current labels with remove buttons
        for idx, label in enumerate(st.session_state.labels):
            col_label, col_btn = st.columns([4, 1])
            with col_label:
                st.text(f"🏷️ {label}")
            with col_btn:
                if st.button("❌", key=f"remove_{idx}"):
                    if len(st.session_state.labels) > 2:
                        st.session_state.labels.pop(idx)
                        st.rerun()
                    else:
                        st.error(t("error_min_labels"))
        
        # Add new label
        new_label = st.text_input(
            t("add_label"),
            placeholder=t("new_label_placeholder")
        )
        if st.button(f"➕ {t('add_label')}", use_container_width=True):
            if new_label and new_label.strip():
                st.session_state.labels.append(new_label.strip())
                st.rerun()
        
        # Reset button
        if st.button(f"🔄 {t('reset_labels')}", use_container_width=True):
            default_labels = DEFAULT_LABELS_ES if st.session_state.language == "es" else DEFAULT_LABELS_EN
            st.session_state.labels = default_labels.copy()
            st.rerun()
        
        st.markdown("---")
        
        # Threshold slider
        threshold = st.slider(
            t("threshold"),
            min_value=0.0,
            max_value=1.0,
            value=0.5,
            step=0.05,
            help=t("threshold_help")
        )
    
    # Classification button
    st.markdown("---")
    if st.button(f"{t('classify_button')}", use_container_width=True, type="primary"):
        if not message or not message.strip():
            st.error(t("error_empty_message"))
        elif len(st.session_state.labels) < 2:
            st.error(t("error_min_labels"))
        else:
            with st.spinner("Clasificando..."):
                result = classify_message(model, message, st.session_state.labels)
                formatted_result = format_result_for_display(result, threshold)
                
                if formatted_result["top_label"] != "N/A":
                    # Results section
                    st.markdown(f"## {t('results_section')}")
                    
                    # Top prediction card
                    top_score = formatted_result["top_score"]
                    confidence_class = "confidence-high" if top_score >= 0.7 else ("confidence-medium" if top_score >= 0.4 else "confidence-low")
                    
                    st.markdown(f"""
                    <div class="result-card">
                        <h3>{t('top_prediction')}</h3>
                        <h2 style="color: {get_confidence_color(top_score)};">{formatted_result['top_label']}</h2>
                        <p class="{confidence_class}">{t('confidence')}: {top_score:.2%}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Low confidence warning
                    if not formatted_result["above_threshold"]:
                        st.warning(t("warning_low_confidence"))
                    
                    # Visualization
                    st.markdown(f"### {t('all_scores')}")
                    
                    # Create bar chart
                    labels_list = [r["label"] for r in formatted_result["all_results"]]
                    scores_list = [r["score"] for r in formatted_result["all_results"]]
                    colors_list = [get_confidence_color(s) for s in scores_list]
                    
                    fig = go.Figure(data=[
                        go.Bar(
                            y=labels_list,
                            x=scores_list,
                            orientation='h',
                            marker=dict(color=colors_list),
                            text=[f"{s:.2%}" for s in scores_list],
                            textposition='auto',
                        )
                    ])
                    
                    fig.update_layout(
                        title=t("all_scores"),
                        xaxis_title=t("confidence"),
                        yaxis_title="",
                        height=max(300, len(labels_list) * 60),
                        showlegend=False,
                        xaxis=dict(range=[0, 1])
                    )
                    
                    st.plotly_chart(fig, use_container_width=True)
                    
                    # Results table
                    df = pd.DataFrame(formatted_result["all_results"])
                    df["score"] = df["score"].apply(lambda x: f"{x:.2%}")
                    df.columns = ["Categoría" if st.session_state.language == "es" else "Category", 
                                  t("confidence")]
                    st.dataframe(df, use_container_width=True, hide_index=True)

# SPRINT 2: Coming Soon
elif st.session_state.current_sprint == "sprint_2":
    st.markdown(f'<div class="sprint-header"><h2>📝 {t("sprint_2")}</h2></div>', unsafe_allow_html=True)
    st.info(f"## {t('coming_soon')}\n\n{t('coming_soon_desc')}")
    st.markdown("""
    ### Características planeadas / Planned Features:
    - 🔤 NER (Named Entity Recognition) para extraer información clínica
    - 📄 Conversión de texto libre a JSON estructurado
    - 🏥 Extracción de síntomas, medicamentos, y datos demográficos
    """)

# SPRINT 3: Coming Soon
elif st.session_state.current_sprint == "sprint_3":
    st.markdown(f'<div class="sprint-header"><h2>📋 {t("sprint_3")}</h2></div>', unsafe_allow_html=True)
    st.info(f"## {t('coming_soon')}\n\n{t('coming_soon_desc')}")
    st.markdown("""
    ### Características planeadas / Planned Features:
    - 📝 Generación de notas SOAP
    - 🔍 Auto-auditoría para reducir alucinaciones
    - ✅ Validación de coherencia clínica
    """)

# SPRINT 4: Coming Soon
elif st.session_state.current_sprint == "sprint_4":
    st.markdown(f'<div class="sprint-header"><h2>🔍 {t("sprint_4")}</h2></div>', unsafe_allow_html=True)
    st.info(f"## {t('coming_soon')}\n\n{t('coming_soon_desc')}")
    st.markdown("""
    ### Características planeadas / Planned Features:
    - 📚 RAG (Retrieval-Augmented Generation) sobre guías clínicas
    - 🔗 Respuestas con evidencia citada
    - 📖 Consulta de protocolos médicos
    """)

# DOCUMENTATION
elif st.session_state.current_sprint == "documentation":
    st.markdown(f'<div class="sprint-header"><h2>{t("doc_title")}</h2></div>', unsafe_allow_html=True)
    
    # What is Zero-Shot Triage
    with st.expander(f"### {t('doc_what_is')}", expanded=True):
        st.markdown(t("doc_what_is_content"))
        st.markdown("""
        **Modelo utilizado / Model used:** 
        - `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli`
        - Multilingüe (soporta español, inglés, y otros idiomas)
        - Entrenado en tareas de inferencia de lenguaje natural (NLI)
        """)
    
    # How to use
    with st.expander(f"### {t('doc_how_to')}", expanded=True):
        st.markdown(t("doc_how_to_content"))
    
    # Interpretation
    with st.expander(f"### {t('doc_interpret')}", expanded=True):
        st.markdown(t("doc_interpret_content"))
    
    # Ethics
    with st.expander(f"### {t('doc_ethics')}", expanded=True):
        st.markdown(t("doc_ethics_content"))

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem;">
    <p><strong>ACIE - Asistente Clínico Inteligente y Explicable</strong></p>
    <p>Proyecto Docente-Experimental | UPCH | 2025</p>
    <p>⚠️ Solo para fines educativos - No usar con datos reales de pacientes</p>
</div>
""", unsafe_allow_html=True)
