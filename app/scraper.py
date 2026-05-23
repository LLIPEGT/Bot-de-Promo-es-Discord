"""Scraper responsável por coletar as promoções da TerabyteShop."""

from time import sleep
from typing import Optional

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

from app.config import MIN_DISCOUNT_PERCENT, PROMO_URL, SCRAPE_WAIT_SECONDS
from app.models import Promocao


def configure_driver() -> webdriver.Chrome:
    """Configura e retorna o driver Chrome usado pelo scraper."""
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    )
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=chrome_options)


def parse_product(product) -> Optional[Promocao]:
    """Extrai os dados de um produto e retorna uma Promocao.

    Retorna None quando o produto não atende ao critério de desconto.
    """
    try:
        percent_text = product.find_element(By.CLASS_NAME, "number").text
        percent_value = int(percent_text.replace("%", ""))
        if percent_value <= MIN_DISCOUNT_PERCENT:
            return None

        nome = product.find_element(By.CLASS_NAME, "product-item__name").text
        antigo = product.find_element(By.CLASS_NAME, "product-item__old-price").find_element(By.TAG_NAME, "span").text
        novo = product.find_element(By.CLASS_NAME, "product-item__new-price").find_element(By.TAG_NAME, "span").text
        link = product.find_element(By.CLASS_NAME, "product-item__name").get_attribute("href")
        image = product.find_element(By.CLASS_NAME, "image-thumbnail").get_attribute("src")

        return Promocao(nome=nome, antigo=antigo, novo=novo, percent=percent_value, link=link, image=image)
    except Exception:
        return None


def coletar_promocoes() -> list[Promocao]:
    """Coleta todas as promoções válidas da página de promoções."""
    driver = configure_driver()
    try:
        driver.get(PROMO_URL)
        sleep(SCRAPE_WAIT_SECONDS)

        products = driver.find_elements(By.CLASS_NAME, "product-item")
        print(f"Found {len(products)} products on the page.")

        promocoes: list[Promocao] = []
        for product in products:
            promocao = parse_product(product)
            if promocao is not None:
                promocoes.append(promocao)

        return promocoes
    finally:
        driver.quit()
