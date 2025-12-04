# Guía de Solución de Problemas - ACIE

## ⚠️ Error: WebSocketHandler TypeError

### Síntoma
Al ejecutar `streamlit run src/app.py` ves errores en la consola como:

```
TypeError: WebSocketHandler.__init__() missing 2 required positional arguments: 'application' and 'request'
```

### ¿La aplicación funciona?
**SÍ** - A pesar de estos errores en la consola, la aplicación **FUNCIONA CORRECTAMENTE**.

### Explicación
Este es un problema de compatibilidad conocido entre:
- Python 3.10
- Tornado 6.5.2
- Streamlit 1.40.0

Los errores ocurren cuando el navegador intenta establecer conexiones WebSocket, pero **NO afectan** la funcionalidad principal de la aplicación.

### ¿Qué funciona?
✅ La interfaz se carga correctamente  
✅ Pued es ingresar mensajes  
✅ La clasificación funciona  
✅ Las visualizaciones se muestran  
✅ El cambio de idioma funciona  
✅ Las etiquetas editables funcionan  

### ¿Qué podría no funcionar perfectamente?
⚠️ Actualizaciones en tiempo real pueden ser más lentas  
⚠️ La recarga automática al editar código podría no funcionar  

### Solución Recomendada

**Opción 1: Ignorar los errores** (Recomendado)
- La aplicación funciona correctamente
- Solo ignora los mensajes de error en la terminal
- Abre tu navegador en http://localhost:8501

**Opción 2: Crear un entorno virtual limpio**
```bash
# Crear entorno virtual
python3 -m venv venv

# Activar
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
streamlit run src/app.py
```

**Opción 3: Usar Python 3.11 o 3.12** (Si tienes instalado)
```bash
python3.11 -m pip install -r requirements.txt
python3.11 -m streamlit run src/app.py
```

## Error: ModuleNotFoundError

### Síntoma
```
ModuleNotFoundError: No module named 'streamlit'
```

### Solución
```bash
python3 -m pip install -r requirements.txt
```

## Error: Model Download Fails

### Síntoma
- La aplicación se queda "cargando" indefinidamente
- Errores de conexión a Hugging Face

### Solución
1. Verifica tu conexión a internet
2. El modelo mDeBERTa (~500MB) se descarga en el primer uso
3. Ten paciencia, puede tomar 5-10 minutos
4. El modelo se guarda en caché para usos futuros

## Puerto 8501 Ocupado

### Síntoma
```
OSError: [Errno 48] Address already in use
```

### Solución
```bash
# Opción 1: Usar otro puerto
streamlit run src/app.py --server.port 8502

# Opción 2: Matar el proceso en el puerto 8501
lsof -ti:8501 | xargs kill -9
```

## La aplicación no muestra cambios de código

### Solución
1. Detén el servidor (Ctrl+C)
2. Reinicia: `streamlit run src/app.py`
3. O usa el botón "Rerun" en la esquina superior derecha de la interfaz

## Problemas de rendimiento

### La primera clasificación es muy lenta

**Normal** - El modelo se carga en la primera ejecución. Las clasificaciones subsiguientes son instantáneas.

### Todas las clasificaciones son lentas

1. Verifica que el modelo está en caché:
   - Debería mostrar "Using cached model" en la consola
2. Revisa el uso de CPU/memoria de tu sistema
3. Considera cerrar otras aplicaciones

## Preguntas Frecuentes

### ¿Debo preocuparme por los errores de WebSocket?
**No** - La aplicación funciona correctamente a pesar de estos errores. Son solo mensajes de advertencia en la terminal.

### ¿Puedo usar la aplicación sin internet?
**Sí**, una vez que el modelo se haya descargado la primera vez. El modelo se guarda en:
```
~/.cache/huggingface/hub/
```

### ¿Cómo detengo la aplicación?
Presiona `Ctrl+C` en la terminal donde ejecutaste `streamlit run`.

### ¿Los datos que ingreso se guardan?
**No** - Por diseño, la aplicación no guarda ningún dato ingresado para proteger la privacidad.

## Contacto y Soporte

Este es un proyecto educativo. Para problemas:

1. Revisa esta guía de solución de problemas
2. Consulta el [README.md](README.md)
3. Lee la [GUIA_USUARIO.md](GUIA_USUARIO.md)
4. Revisa la documentación integrada en la aplicación

---

**Última actualización**: Diciembre 2025  
**Versión aplicación**: 1.0.0
