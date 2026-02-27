# 1.Começa com uma imagem oficial do Python 
FROM python:3.10-slim

# 2. Define onde os arquivos vão ficar dentro do container

WORKDIR /app

# Atualizar o pip antes de instalar os requisitos deu erro na build 

RUN pip install --upgrade pip 

# 3. Copia a lista de pacotes e instala 
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copia todo o resto do código do seu projeto para dentro do container
COPY . .

# 5. Expõe a porta que o Django usa 
EXPOSE 8000

# 6. Comando para ligar o servidor quando o container iniciar
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
