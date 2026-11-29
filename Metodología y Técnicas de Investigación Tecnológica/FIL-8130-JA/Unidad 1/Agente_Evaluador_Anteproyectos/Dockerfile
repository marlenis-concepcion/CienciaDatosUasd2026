# Thesis proposal evaluator agent (APA 7 + AI), English or Spanish
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY evaluator/ evaluator/
COPY examples/ examples/
COPY app.py .
COPY assets/ assets/
COPY .streamlit/ .streamlit/
EXPOSE ####
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=####", "--browser.gatherUsageStats=false"]
