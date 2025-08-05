import re

from playwright.sync_api import ElementHandle, Page, Playwright, sync_playwright

from app import config
from models.product import Product


def create_browser(p: Playwright) -> Page:
    """
    Cria o browser e retorna a página

    Returns:
        Page: Página a ser controlada
    """

    options = []

    if config.DOCKER:
        options += [
            "--no-sandbox",
            "--disable-dev-shm-usage",
            "--disable-gpu",
        ]

    browser = p.chromium.launch(headless=False, args=options)
    context = browser.new_context(
        viewport={"width": 1280, "height": 720},
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
    )
    page = context.new_page()
    page.set_default_timeout(15 * 1000)
    page.set_default_navigation_timeout(15 * 1000)

    return page


def access_website_per_product(page: Page, product: str) -> None:
    """
    Acessa a página da lista de produtos do Mercado Livre e aguarda carregar

    Args:
        page (Page): Página a ser controlada
        product (str): Nome do produto a ser acessado
    """
    url_base = "https://lista.mercadolivre.com.br/"
    product_url = f"{url_base}{product}"
    access_website(page, product_url)


def access_website(page: Page, url: str) -> None:
    """
    Acessa a página desejada e aguarda carregar

    Args:
        page (Page): Página a ser controlada
        url (str): URL da página para acessar
    """
    try:
        config.LOGGER.info(f"Acessando a página '{url.strip()}'...")
        page.goto(url)
    except Exception as e:
        config.LOGGER.fatal(f"Erro ao acessar a página {url}: {e}")


def search_product(page: Page, product: str) -> None:
    """
    Busca o produto desejado e aguarda carregar

    Args:
        page (Page): Página a ser controlada
        product (str): Produto a ser buscado
    """
    try:
        config.LOGGER.info(f"Buscando o produto {product}...")
        page.fill(".nav-search-input", product)
        page.click(".nav-search-btn")
        page.wait_for_load_state("load")
        page.wait_for_timeout(1500)
    except Exception as e:
        config.LOGGER.fatal(f"Erro ao buscar o produto {product}: {e}")


def filter_by_price(
    page: Page, min_price: float = None, max_price: float = None
) -> None:
    """
    Filtra os produtos por faixa de preço

    Args:
        page (Page): Página a ser controlada
        min_price (float): Preço minimo
        max_price (float): Preço maximo
    """
    try:
        config.LOGGER.info("Filtrando por preços...")
        page.wait_for_selector(
            '//button[@aria-label="Mais relevantes"]', state="attached"
        )
        page.wait_for_timeout(2000)
        page.click('//button[@aria-label="Mais relevantes"]')
        page.click('//li[@data-key="price_asc"]')
        page.wait_for_load_state("load")
        page.wait_for_timeout(1500)

        if min_price:
            page.fill('//input[@data-testid="Minimum-price"]', str(min_price))

        if max_price:
            page.fill('//input[@data-testid="Maximum-price"]', str(max_price))

        if min_price or max_price:
            page.click(
                '//form[contains(@class, "ui-search-range-filter--price")]'
                '//button[@class="ui-search-range-filter__action-btn"]'
            )
            page.wait_for_load_state("load")
            page.wait_for_timeout(1500)
    except Exception as e:
        config.LOGGER.fatal(f"Erro ao filtrar os produtos: {e}")


def get_products(page: Page, limit: int = None) -> list[ElementHandle]:
    """
    Busca os produtos da página atual

    Args:
        page (Page): Página a ser controlada

    Returns:
        list: Lista de produtos
    """
    products = page.query_selector_all(".ui-search-layout__item")

    if not products:
        raise Exception("Produto final/similar não encontrado no Mercado Livre")

    if limit:
        return products[:limit]

    return products


def filter_products_infos(products: list[ElementHandle]) -> list[Product]:
    """
    Filtra as informações dos produtos

    Args:
        products (list): Lista de produtos

    Returns:
        list: Lista de produtos com informações filtradas
    """
    filtered_products: list[Product] = []
    for product in products:
        average_ratting = None
        total_reviews = None

        name = product.query_selector('//a[@target="_self"]').text_content()
        link = product.query_selector('//a[@target="_self"]').get_attribute("href")
        price = product.query_selector(
            '//span[@class="andes-money-amount andes-money-amount--cents-superscript"]'
            '/span[@class="andes-money-amount__fraction"]'
        ).text_content()
        price = re.sub("[^0-9,.]", "", price)
        price = re.sub(",", ".", price)
        if not re.match(r"[.]\d\d", price):
            price = price + ".00"

        span_average_ratting = product.query_selector(
            '//span[@class="poly-reviews__rating"]'
        )
        if span_average_ratting:
            average_ratting = span_average_ratting.text_content()
            total_reviews = product.query_selector(
                '//span[@class="poly-reviews__total"]'
            ).text_content()
            total_reviews = re.sub("[^0-9,.]", "", total_reviews)
            total_reviews = re.sub(",", ".", total_reviews)
            if not re.match(r"[.]\d\d", total_reviews):
                total_reviews = total_reviews + ".00"

        _product = Product(
            name=name,
            price=price,
            rating=average_ratting,
            reviews=total_reviews,
            url=link,
        )
        filtered_products.append(_product)

    return filtered_products


def upload_file(page: Page, file_path: str) -> None:
    """
    Envia o arquivo Excel para o SharePoint

    Args:
        page (Page): Página do navegador
        file_path (str): Caminho do arquivo Excel
    """
    try:
        page.click('//button[@data-automationid="uploadCommand"]')
        page.wait_for_timeout(500)
        with page.expect_file_chooser() as file_chooser_info:
            page.click('//button[@data-automationid="uploadFileCommand"]')
        file_chooser = file_chooser_info.value
        file_chooser.set_files(file_path)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(1000)
    except Exception as e:
        config.LOGGER.fatal(f"Erro ao enviar o arquivo: {e}")


def verify_file_exists_into_sharepoint(page: Page, replace: bool = False) -> None:
    """
    Verifica se o arquivo existe no SharePoint e, se `replace` for True,
    substitui o arquivo existente pelo novo.

    Args:
        page (Page): Página do navegador.
        replace (bool, opcional): Se True, substitui o arquivo existente. Defaults to False.
    """

    if not replace:
        return

    if btn := page.query_selector('//button[@name="Substituir"]'):
        btn.click()
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(2000)


def do_scrapping():
    """
    Realiza o scrapping do Mercado Livre e retorna uma lista de produtos

    - Acessa a página da lista de produtos do Mercado Livre
    - Filtra os produtos por faixa de preço
    - Coleta as informações dos produtos com base nos filtros
    - Retorna uma lista de produtos com nome, preço, rating e quantidade de reviews

    Returns:
        list: Lista de produtos
    """

    config.LOGGER.info("Iniciando o scrapping...")
    with sync_playwright() as playwright:
        page = create_browser(playwright)

        # Disponível para caso queiram testar
        # 1° Método de acesso (Pesquisa manual - Mais lento e menos acertivo)
        # access_website(page, "https://www.mercadolivre.com.br/")
        # search_product(page, "notebook gamer")

        # 2° Método de acesso (Pesquisa automática por URL)
        access_website_per_product(page, config.PRODUCT)

        filter_by_price(page, config.MIN_PRICE, config.MAX_PRICE)
        products = get_products(page, config.LIMIT)
        products_infos = filter_products_infos(products)

    return products_infos


def upload_file_into_sharepoint() -> None:
    """
    Realiza o upload do arquivo Excel gerado para o Sharepoint

    Nota: Esse método assume que o arquivo Excel gerado esteja na variável
    de configuração `EXCEL_FILEPATH` e que o URL do Sharepoint esteja na
    variável de configuração `SHAREPOINT_URL`.
    """

    config.LOGGER.info("Upload do arquivo para o Sharepoint...")
    with sync_playwright() as playwright:
        page = create_browser(playwright)
        access_website(page, config.SHAREPOINT_URL)
        upload_file(page, config.EXCEL_FILEPATH)
        verify_file_exists_into_sharepoint(page, replace=True)
        config.LOGGER.info("Arquivo enviado com sucesso!")
