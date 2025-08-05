# Imagem base com Python
FROM python:3.11-slim

# Evita prompts interativos
ENV DEBIAN_FRONTEND=noninteractive

# Instala dependências do sistema
RUN apt-get update && apt-get install -y \
curl \
wget \
gnupg \
git \
unzip \
xvfb \
libglib2.0-0 \
libnss3 \
libatk1.0-0 \
libatk-bridge2.0-0 \
libcups2 \
libdrm2 \
libxcomposite1 \
libxdamage1 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libpangocairo-1.0-0 \
    libxshmfence1 \
    libxfixes3 \
    libxext6 \
    libx11-xcb1 \
    libx11-6 \
    libxcb1 \
    libgtk-3-0 \
    libxrender1 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*
    
    # Cria diretório do app
WORKDIR /app

# Copia arquivos
COPY pyproject.toml poetry.lock* ./

# Instala Poetry
RUN pip install --no-cache-dir poetry

# Instala dependências
RUN poetry config virtualenvs.create false \
&& poetry install --no-interaction --no-ansi --no-root

# Instala Playwright e os browsers
RUN pip install playwright && playwright install --with-deps chromium

# Copia código-fonte
COPY . .

# Entrypoint padrão (pode ser sobrescrito com argumentos)
RUN chmod +x /app/start.sh

ENTRYPOINT ["/app/start.sh"]
