import os
import dotenv
import logging
import argparse


# --------------- Configuração de execução --------------- #
dotenv.load_dotenv()

parser = argparse.ArgumentParser()
parser.add_argument("--docker", action="store_true", help="Modo docker.")
parser.add_argument("--path", type=str, default=".", help="Caminho onde o arquivo Excel deve ser salvo.")
parser.add_argument("--filename", type=str, default="products", help="Nome do arquivo Excel.")
parser.add_argument("--product", type=str, default="notebook", help="Produto a ser buscado.")
parser.add_argument("--min_price", type=float, help="Preço minimo.")
parser.add_argument("--max_price", type=float, help="Preço maximo.")
parser.add_argument("--limit", type=int, default=5, help="Limite de produtos a serem coletados.")
parser.add_argument("--sharepoint_url", type=str, default=os.getenv("SHAREPOINT_URL"), help="URL do Sharepoint.")

args = parser.parse_args()


# --------------- Configuração do logger --------------- #
LOGGER = logging.getLogger("main_logger")
LOGGER.setLevel(logging.DEBUG)

formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

file_handler = logging.FileHandler("logs.log")
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)
console_handler.setFormatter(formatter)

LOGGER.addHandler(file_handler)
LOGGER.addHandler(console_handler)


# --------------- Configuração do Playwright --------------- #
DOCKER: bool = args.docker


# --------------- Configuração do Mercado Livre --------------- #
PRODUCT: str = args.product
MIN_PRICE: float = args.min_price
MAX_PRICE: float = args.max_price
LIMIT: int = args.limit

# --------------- Configuração do sharepoint --------------- #
SHAREPOINT_URL: str = args.sharepoint_url


# --------------- Configuração do Excel --------------- #
filename: str = args.filename
if not filename.endswith(".xlsx"):
    filename = f"{filename}.xlsx"

EXCEL_PATH: str = args.path

if EXCEL_PATH and not os.path.exists(EXCEL_PATH):
    os.makedirs(EXCEL_PATH)

EXCEL_FILENAME: str = filename
EXCEL_FILEPATH: str = os.path.abspath(os.path.join(EXCEL_PATH, EXCEL_FILENAME))

LOGGER.debug('Configurações carregadas com sucesso!')
