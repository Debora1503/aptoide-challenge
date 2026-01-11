# 1. Imagem base oficial do Python 
FROM python:3.13-slim

# 2. Definir o diretório 
WORKDIR /app

# 3. Copia o arquivo de requisitos para instalar as dependências
COPY requirements.txt .

# 4. Instala as bibliotecas do requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copia copia o codigo para o container
COPY . .

# 6. Informa que o container usará a porta 8000
EXPOSE 8000

# 7. Comando para rodar a API quando o container iniciar
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]