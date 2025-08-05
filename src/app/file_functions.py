from app import config
from components import excel
from models.product import Product


def create_sheet_and_save(products: list[Product]) -> None:
    """
    Cria um novo Workbook, adiciona os produtos recebidos como parametro
    e salva em um arquivo Excel com o nome especificado na variavel
    de ambiente EXCEL_FILENAME.

    Args:
        products (list[Product]): Lista de produtos a serem adicionados
            ao Worksheet.
    """

    workbook = excel.create_workbook()
    worksheet = excel.create_worksheet(workbook)
    excel.add_products_to_worksheet(worksheet, products)
    excel.format_worksheet(worksheet)
    excel.save_workbook(workbook)

    config.LOGGER.info("Sheet criada e salva com sucesso!")
