FROM python:3.11-slim

WORKDIR /mcp

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY server.py .

ENV PROJECT_ROOT=/project

CMD ["python", "server.py"]
