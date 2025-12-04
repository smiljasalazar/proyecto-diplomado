# Guía de Usuario - ACIE Sistema de Triaje

## 🏥 Introducción

Bienvenido al **ACIE (Asistente Clínico Inteligente y Explicable)**, un sistema de triaje de mensajes de pacientes usando Inteligencia Artificial. Esta aplicación te permite clasificar mensajes clínicos en diferentes categorías de urgencia usando el modelo mDeBERTa.

## 🚀 Inicio Rápido

### 1. Instalación

```bash
# Navegar al directorio del proyecto
cd /Users/smiljaandreasalazarcortez/Desktop/PROYECTO_T_L1/Proyecto_T_L-1

# Instalar dependencias
python3 -m pip install -r requirements.txt
```

### 2. Ejecutar la Aplicación

```bash
python3 -m streamlit run src/app.py
```

La aplicación se abrirá automáticamente en tu navegador en: http://localhost:8501

## 📋 Guía de Uso

### Seleccionar Idioma

1. En la barra lateral izquierda, encuentra el selector **"Idioma"** / **"Language"**
2. Elige entre **Español** o **English**
3. Toda la interfaz se actualizará automáticamente

### Clasificar un Mensaje

#### Opción 1: Escribir un Mensaje

1. Escribe o pega el mensaje del paciente en el área de texto grande
2. Ejemplo: *"Tengo un dolor muy fuerte en el pecho y se me duerme el brazo izquierdo"*

#### Opción 2: Usar Ejemplos Rápidos

1. Haz clic en cualquiera de los botones de ejemplo debajo del área de texto
2. El mensaje se cargará automáticamente
3. Son 4 ejemplos predefinidos que cubren diferentes escenarios

### Personalizar Categorías de Triaje

Las categorías **predeterminadas** en español son:
- Urgencia Vital (Roja)
- Consulta Administrativa
- Renovación de Receta
- Consulta Médica No Urgente

#### Agregar una Nueva Categoría

1. En la sección **"Categorías de Triaje (Editables)"** en el panel derecho
2. Escribe el nombre de la nueva categoría en el campo de texto
3. Haz clic en **"➕ Agregar nueva categoría"**

#### Eliminar una Categoría

1. Haz clic en el botón **"❌"** junto a la categoría que deseas eliminar
2. **Nota**: Debes tener al menos 2 categorías para clasificar

#### Restaurar Categorías Predeterminadas

1. Haz clic en **"🔄 Restablecer categorías por defecto"**
2. Las categorías volverán a los valores originales según el idioma seleccionado

### Ajustar el Umbral de Confianza

1. Usa el **slider** (barra deslizante) en la sección derecha
2. Valores de **0.0** a **1.0** (predeterminado: 0.5)
3. **¿Para qué sirve?**
   - Si la predicción tiene una confianza **menor** al umbral, aparecerá una advertencia
   - Ayuda a identificar clasificaciones poco confiables

### Ejecutar la Clasificación

1. Haz clic en el botón grande **"🔍 Clasificar Mensaje"**
2. El modelo procesará el mensaje (toma 1-2 segundos)
3. Los resultados aparecerán automáticamente

## 📊 Interpretar los Resultados

### Predicción Principal

Una tarjeta destacada mostrará:
- **Categoría más probable**
- **Porcentaje de confianza**
- **Color según nivel de confianza**:
  - 🟢 **Verde** (≥ 70%): Alta confianza - el modelo está muy seguro
  - 🟡 **Amarillo** (40%-70%): Confianza media - revisar con criterio
  - 🔴 **Rojo** (< 40%): Baja confianza - se recomienda revisión manual

### Advertencia de Baja Confianza

Si la predicción está **por debajo del umbral** establecido, verás:
> ⚠️ **Advertencia**: La confianza está por debajo del umbral establecido

Esto significa que debes tener precaución y considerar una revisión manual.

### Gráfico de Barras

- Muestra **todas las categorías** con sus puntuaciones
- Las barras están **coloreadas** según el nivel de confianza
- Los porcentajes se muestran al final de cada barra

### Tabla de Resultados

Una tabla detallada con:
- Todas las categorías
- Porcentajes de confianza para cada una
- Ordenadas de mayor a menor confianza

## 🗂️ Navegación por Sprints

En la barra lateral encontrarás botones para cada Sprint del proyecto:

### 🏥 Sprint 1: Triaje Zero-Shot (ACTIVO)
- **Funcionalidad completa** de clasificación de mensajes
- Todo lo descrito en esta guía

### 📝 Sprint 2: NER y Estructuración (Próximamente)
- Extracción de entidades clínicas
- Conversión a JSON estructurado

### 📋 Sprint 3: Generador SOAP (Próximamente)
- Generación de notas SOAP
- Auto-auditoría para reducir alucinaciones

### 🔍 Sprint 4: RAG sobre Guías Clínicas (Próximamente)
- Consulta de documentación médica
- Respuestas con evidencia citada

### 📚 Documentación y Ayuda
- Información detallada sobre el modelo
- Cómo usar el sistema
- Interpretación de resultados
- Consideraciones éticas

## ❓ Preguntas Frecuentes

### ¿Qué es "Zero-Shot"?

Es una técnica de IA que permite clasificar textos **sin entrenamiento previo específico**. El modelo mDeBERTa ya fue entrenado en tareas generales de comprensión de lenguaje, por lo que puede clasificar mensajes clínicos sin haber visto ejemplos médicos específicos.

### ¿El modelo funciona en otros idiomas?

Sí, mDeBERTa es **multilingüe**. Además de español e inglés, puede entender otros idiomas, aunque la precisión puede variar.

### ¿Puedo usar mensajes reales de pacientes?

**⚠️ NO**. Este sistema es **solo para fines educativos** y usa datos simulados. No uses información real de pacientes sin:
- Autorización adecuada
- Medidas de privacidad implementadas (como anonimización)
- Cumplimiento con regulaciones (HIPAA, GDPR, etc.)

### ¿Por qué el modelo tarda en cargar la primera vez?

En la **primera ejecución**, el modelo se descarga desde Hugging Face (~500 MB). Después de eso, se guarda en caché y las clasificaciones son instantáneas.

### ¿Qué hago si la confianza es baja?

Si la predicción tiene baja confianza:
1. **Revisa el mensaje**: ¿Está claro? ¿Tiene errores ortográficos?
2. **Considera el contexto**: Algunos mensajes son ambiguos por naturaleza
3. **Revisión manual**: Usa criterio clínico profesional
4. **No confíes ciegamente**: El sistema es una **herramienta de apoyo**, no un sustituto del juicio médico

### ¿Puedo clasificar varios mensajes a la vez?

En la versión actual, se clasifica **un mensaje a la vez**. Esta funcionalidad estará disponible en futuras actualizaciones.

## ⚠️ Limitaciones y Consideraciones Éticas

### Limitaciones Técnicas

- El modelo puede **no entender** jerga local o modismos
- La precisión depende de la **claridad del mensaje**
- Requiere **conexión a internet** en la primera carga
- No es determinístico al 100%

### Consideraciones Éticas

- **Solo datos simulados**: No uses información real de pacientes
- **Herramienta de apoyo**: No sustituye al profesional médico
- **Sesgos potenciales**: Los modelos de IA pueden tener sesgos implícitos
- **Validación necesaria**: Siempre verifica las clasificaciones con criterio experto
- **Privacidad**: Toda información debe ser manejada conforme a normativas de protección de datos

## 🛠️ Solución de Problemas

### La aplicación no inicia

```bash
# Verifica que las dependencias estén instaladas
python3 -m pip install -r requirements.txt

# Verifica la versión de Python (debe ser 3.8+)
python3 --version
```

### Error al cargar el modelo

- **Verifica tu conexión a internet** (necesaria para descargar el modelo)
- **Espera unos segundos**: La primera carga puede tomar 5-10 segundos
- **Reinicia la aplicación**: Presiona Ctrl+C en la terminal y vuelve a ejecutar

### Los resultados no aparecen

- Asegúrate de que el **mensaje no esté vacío**
- Verifica que haya **al menos 2 categorías** de triaje
- Revisa la **consola** por mensajes de error

### El idioma no cambia

- Haz clic en el selector de idioma
- La página se **recargará automáticamente**
- Las categorías se resetearán a los valores predeterminados del nuevo idioma

## 📞 Soporte

Esta es una aplicación educativa desarrollada como parte del proyecto ACIE - UPCH.

Para reportar problemas o sugerencias:
1. Revisa esta guía completa
2. Consulta la sección **"Documentación y Ayuda"** en la aplicación
3. Verifica la configuración de tu entorno de Python

## 📚 Recursos Adicionales

- **Modelo usado**: [MoritzLaurer/mDeBERTa-v3-base-mnli-xnli](https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli)
- **Framework**: [Streamlit](https://streamlit.io)
- **Transformers**: [Hugging Face Transformers](https://huggingface.co/transformers)

---

**Versión**: 1.0.0  
**Fecha**: Diciembre 2025  
**Proyecto**: ACIE - Asistente Clínico Inteligente y Explicable  
**Institución**: Universidad Peruana Cayetano Heredia (UPCH)
