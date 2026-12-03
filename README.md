# Analizador de Sentimientos en la Nube

**Estudiante:** Juana Idalia Melgar
**Asignatura:** Computación en la Nube
**Docente:** Ing. Asalia Zavala

## Descripción
Aplicación Streamlit que clasifica reseñas como Positivo, Negativo o Neutral, mostrando la confianza estimada.

## Datos
[Amazon Fine Food Reviews (Kaggle)](https://www.kaggle.com/datasets/snap/amazon-fine-food-reviews). Etiquetas: 1–2 Negativo; 3 Neutral; 4–5 Positivo. Dataset en inglés.

## Enlaces obligatorios
- **Google Colab (lectura pública):** [Pegar enlace después de subir el notebook]
- **GitHub:** [Pegar enlace del repositorio público]
- **Streamlit:** [Pegar URL pública después del despliegue]

## Modelo y evaluación
El archivo `modelo_sentimientos.joblib` incluido es **solo una demostración entrenada con 30 frases de ejemplo**, no con Kaggle. Para completar la actividad: ejecutar `entrenamiento.ipynb` en Google Colab con el dataset real; verificar accuracy y matriz de confusión; descargar el modelo y **reemplazar** el archivo demostrativo antes de publicar. No se atribuyen métricas al entrenamiento de Kaggle hasta ejecutarlo.

## Ejecutar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicación
1. Subir todos los archivos a un repositorio público de GitHub (rama `main`).
2. Abrir https://share.streamlit.io/ y conectar GitHub.
3. Crear app seleccionando repositorio, rama `main` y archivo `app.py`.
4. Probar reseña positiva, negativa y neutral; comprobar que carga sin errores.
5. Compartir el notebook Colab con acceso de lectura mediante enlace.

## Evidencias requeridas
Guardar las capturas reales en `evidencias/` e insertarlas aquí:

**Evaluación en Google Colab:**

![Accuracy y matriz de confusión](evidencias/evidencia_metricas.png)

**Clasificador en Streamlit:**

![Aplicación funcionando](evidencias/evidencia_streamlit.png)

> Las capturas no están incluidas: deben tomarse después de ejecutar y publicar el proyecto.

## Consideraciones
El dataset de Kaggle es en inglés; las predicciones de reseñas en español no están validadas con este conjunto. Las probabilidades mostradas son estimaciones del clasificador.
