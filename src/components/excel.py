import os

from openpyxl import Workbook
from openpyxl.worksheet.worksheet import Worksheet
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from app.config import LOGGER, EXCEL_FILEPATH
from models.product import Product


def create_workbook() -> Workbook:
    """
    Cria um novo Workbook

    Retorna um novo Workbook vazio, pronto para ser preenchido com dados

    Returns:
        Workbook: O novo Workbook
    """
    LOGGER.info("Criando o Workbook...")
    return Workbook()


def create_worksheet(workbook: Workbook) -> Worksheet:
    """
    Cria a Worksheet ativa no Workbook e renomeia para 'Produtos'

    Args:
        workbook (Workbook): Workbook a ser criado a Worksheet

    Returns:
        Worksheet: Worksheet criada
    """

    LOGGER.info("Criando a Worksheet...")
    sheet = workbook.active
    sheet.title = "Produtos"
    return sheet


def save_workbook(workbook: Workbook) -> None:
    LOGGER.info("Salvando o Workbook...")
    workbook.save(EXCEL_FILEPATH)

    LOGGER.info(f"Arquivo salvo em {EXCEL_FILEPATH}")


def format_worksheet(worksheet: Worksheet) -> None:
    """
    Formata a Worksheet com estilo de tabela.

    Ajusta o tamanho das colunas de acordo com o conte do da coluna,
    centraliza e ajusta o tamanho da fonte, 
    adiciona uma borda na primeira linha e,
    alterna as cores de fundo entre as linhas.

    worksheet (Worksheet): Worksheet a ser formatada
    """
    LOGGER.info("Formatando a Worksheet...")
    for col in worksheet.columns:
        max_length = 0
        column = col[0].column  # Get the column name
        for cell in col:
            if cell.coordinate in worksheet.merged_cells:  # not check merge_cells
                continue
            try:  # Necessary to avoid error on empty cells
                if len(str(cell.value)) > max_length:
                    max_length = len(cell.value)
            except Exception:
                pass
        adjusted_width = (max_length + 2) * 1.2
        worksheet.column_dimensions[get_column_letter(column)].width = adjusted_width

    for col in range(1, worksheet.max_column + 1):
        cell = worksheet.cell(row=1, column=col)
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.font = Font(bold=True, size=12)
        cell.fill = PatternFill(fill_type="solid", start_color="74CCFC")

    for row in range(2, worksheet.max_row + 1):
        for col in range(1, worksheet.max_column + 1):
            cell = worksheet.cell(row=row, column=col)
            cell.alignment = Alignment(
                horizontal="center", vertical="center", wrap_text=True
            )
            cell.font = Font(bold=False, size=12)
            if row % 2 == 0:
                cell.fill = PatternFill(fill_type="solid", start_color="D6EFFC")
            else:
                cell.fill = PatternFill(fill_type="solid", start_color="B7E5FE")

    LOGGER.info("Worksheet formatada com sucesso!")


def add_products_to_worksheet(worksheet: Worksheet, products: list[Product]) -> None:
    """Adiciona produtos ao Worksheet.

    Adiciona a lista de produtos recebida como parâmetro ao Worksheet, criando
    colunas para cada atributo do produto.

    Args:
        worksheet (Worksheet): Worksheet a ser adicionado os produtos.
        products (list[Product]): Lista de produtos a ser adicionada ao Worksheet.
    """
    LOGGER.info("Adicionando produtos ao Worksheet...")

    columns = [
        "Nome",
        "Preço (R$)",
        "Média de Avaliação",
        "Quantidade de Avaliações",
        "Link",
    ]

    for index, column in enumerate(columns, start=1):
        worksheet.cell(row=1, column=index, value=column)

    for index, product in enumerate(products, start=2):
        worksheet.cell(row=index, column=1, value=product.name)
        worksheet.cell(row=index, column=2, value=product.price)
        worksheet.cell(row=index, column=3, value=product.rating)
        worksheet.cell(row=index, column=4, value=product.reviews)
        worksheet.cell(row=index, column=5, value=product.url)

    LOGGER.info("Produtos adicionados ao Worksheet com sucesso!")
