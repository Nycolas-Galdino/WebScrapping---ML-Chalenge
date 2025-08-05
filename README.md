## 📦 Desafio Prático – Mercado Livre

Projeto para coletar informações de produtos do Mercado Livre e exportar para um arquivo Excel.

---

### ✅ Funcionalidades

* Busca de produtos por nome e faixa de preço.
* Limite de resultados por execução.
* Exportação automática para Excel.
* Upload opcional para o SharePoint.
* Compatível com execução local e via Docker.

---

## 🖥️ Execução Local

### 🔧 Pré-requisitos

* Python 3.11+
* [Poetry](https://python-poetry.org/docs/#installation)
* [Playwright](https://playwright.dev/python/docs/intro)

### 📂 Passo a passo

1. **Clone o repositório**

```bash
git clone https://github.com/seu-usuario/desafio-mercado-livre.git
cd desafio-mercado-livre
```

2. **Instale as dependências com o Poetry**

```bash
pip install poetry
poetry install
```

3. **Instale o Playwright e os navegadores**

```bash
pip install playwright
playwright install --with-deps chromium
```

4. **Crie um arquivo `.env` (opcional)**

Se quiser passar a URL do SharePoint via variável de ambiente:

```env
SHAREPOINT_URL="https://seusite.sharepoint.com/sites/exemplo"
```

5. **Execute o projeto**

```bash
poetry run python src/main.py
```

---

## 🐳 Execução com Docker

### 🛠️ Pré-requisitos

* Docker instalado

### 📦 Build da imagem

```bash
docker build -t desafio-ml .
```

### ▶️ Execução do container

```bash
docker run --rm desafio-ml
```

Você pode passar argumentos para customizar:

```bash
docker run --rm desafio-ml \
    --product=monitor \
    --min_price=500 \
    --max_price=3000 \
    --limit=10 \
    --filename=monitores \
    --path=/app/
```

---

## ⚙️ Argumentos disponíveis

| Argumento          | Descrição                                    | Padrão         |
| ------------------ | -------------------------------------------- | -------------- |
| `--product`        | Produto a ser buscado                        | `notebook`     |
| `--min_price`      | Preço mínimo                                 | `None`         |
| `--max_price`      | Preço máximo                                 | `None`         |
| `--limit`          | Número máximo de resultados                  | `5`            |
| `--path`           | Caminho onde salvar o arquivo Excel          | `.` (raiz)     |
| `--filename`       | Nome do arquivo Excel (sem extensão `.xlsx`) | `products`     |
| `--docker`         | Modo Docker (ativa ajustes de navegador)     | `False`        |
| `--sharepoint_url` | URL do SharePoint para upload (opcional)     | `.env` ou None |

---

## 📁 Saída do Excel

- O arquivo `.xlsx` será salvo no caminho definido por `--path` com o nome especificado em `--filename`.
- Se especificar uma pasta pública dentro do `--sharepoint_url`, o arquivo subirá dentro do sharepoint
