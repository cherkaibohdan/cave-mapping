FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN useradd --create-home terra && mkdir /data && chown terra:terra /data
COPY api.py store.py server.py bootstrap.py marketing.py seed.json ./
COPY static ./static
USER terra
ENV TERRA_DATA=/data
EXPOSE 8781
CMD ["python", "server.py", "--host", "0.0.0.0", "--port", "8781"]
