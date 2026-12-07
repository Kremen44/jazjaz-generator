# Ker manjsi
FROM python:3.12-slim

# Delovna mapa
WORKDIR /generator

# Knjiznice
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Koda
COPY . .

# okoljske spremenljivke in/oz. port
ENV PORT=5000
EXPOSE 5000

# Zagon v cmd
CMD ["python", "generator.py"]
