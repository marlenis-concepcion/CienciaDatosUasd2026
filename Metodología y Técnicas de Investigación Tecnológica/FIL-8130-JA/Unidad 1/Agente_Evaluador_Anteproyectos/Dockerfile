# Agente evaluador de anteproyectos (APA 7 + IA)
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY evaluador/ evaluador/
COPY ejemplos/ ejemplos/
COPY app.py .
EXPOSE ####
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=####", "--browser.gatherUsageStats=false"]
