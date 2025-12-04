# ACIE - Streamlit Web Interface

Interfaz web bilingüe (ES/EN) para el sistema de triaje clínico usando Streamlit y mDeBERTa.

## 🚀 Inicio Rápido

```bash
# Instalar dependencias
python3 -m pip install -r requirements.txt

# Ejecutar aplicación
python3 -m streamlit run src/app.py
```

La aplicación se abrirá en: http://localhost:8501

## 📁 Estructura

```
src/
├── app.py              # Aplicación principal Streamlit
└── utils/
    ├── __init__.py
    └── triaje_model.py # Utilidades del modelo de triaje
```

## ✨ Características

✅ **Bilingüe**: Español e Inglés completo  
✅ **Etiquetas Editables**: Personaliza categorías de triaje  
✅ **Umbral de Confianza**: Control de sensibilidad  
✅ **Visualizaciones**: Gráficos interactivos con Plotly  
✅ **Navegación por Sprints**: Menú lateral para explorar el proyecto  
✅ **Ejemplos Rápidos**: Mensajes predefinidos para pruebas  
✅ **Documentación Integrada**: Ayuda completa dentro de la app  

## 📖 Documentación

- **[GUIA_USUARIO.md](../GUIA_USUARIO.md)**: Guía completa en español
- **[Walkthrough](/.gemini/antigravity/brain/a7021cc6-3b88-4316-9d08-d69fdfe238c2/walkthrough.md)**: Detalles técnicos de implementación

## 🧪 Uso

### 1. Clasificar un Mensaje

```python
# La aplicación carga automáticamente el modelo mDeBERTa
# Solo ingresa un mensaje y presiona "Clasificar"
```

### 2. Personalizar Categorías

- Agrega nuevas categorías con el botón ➕
- Elimina categorías con ❌
- Restaura por defecto con 🔄

### 3. Ajustar Threshold

Usa el slider para establecer el nivel mínimo de confianza aceptable (0.0 - 1.0).

## 🔧 Requisitos Técnicos

- **Python**: 3.8+
- **Dependencias**:
  - streamlit >= 1.28.0
  - transformers >= 4.35.0
  - torch >= 2.0.0
  - pandas >= 2.0.0
  - plotly >= 5.17.0

## ⚠️ Importante

- **Solo fines educativos**: No usar con datos reales de pacientes
- **Internet requerida**: Para descargar el modelo la primera vez
- **Primera carga lenta**: El modelo (~500 MB) se descarga en la primera ejecución

## 🎯 Sprints

- **Sprint 1**: ✅ Triaje Zero-Shot (COMPLETO)
- **Sprint 2**: 🔜 NER y Estructuración
- **Sprint 3**: 🔜 Generador SOAP
- **Sprint 4**: 🔜 RAG sobre Guías Clínicas

## 📊 Modelo

**mDeBERTa-v3-base-mnli-xnli**
- Modelo multilingüe de Microsoft
- Zero-shot classification
- Soporta ES, EN y otros idiomas
- Fuente: [Hugging Face](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli)

## 🛠️ Desarrollo

### Estructura del Código

**app.py**:
- Interfaz principal con Streamlit
- Sistema de navegación por sprints
- Gestión de estado (session_state)
- Traducciones bilingües
- Visualizaciones con Plotly

**utils/triaje_model.py**:
- Carga del modelo con `@st.cache_resource`
- Funciones de clasificación
- Labels y ejemplos por defecto
- Formateo de resultados

### Añadir Nuevos Sprints

Para agregar funcionalidad de futuros sprints:

1. Actualiza las condiciones en `app.py`:
   ```python
   elif st.session_state.current_sprint == "sprint_2":
       # Tu código para Sprint 2
   ```

2. Agrega las traducciones necesarias al diccionario `TRANSLATIONS`

3. Implementa la lógica específica del sprint

## 📝 Licencia

Proyecto educativo - UPCH 2025

---

**Versión**: 1.0.0  
**Última actualización**: Diciembre 2025
