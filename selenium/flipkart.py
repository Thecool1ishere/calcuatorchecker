from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import quote_plus

driver = webdriver.Chrome()

def get_product_name(card):
    return card.find_element(
        By.XPATH,
        ".//div[normalize-space() and string-length(normalize-space()) > 20 and not(descendant::ul) and not(descendant::li) and not(descendant::span) and not(descendant::img) and not(contains(., '₹'))][1]",
    ).text.strip()

def get_product_rating(card):
    rating_elements = card.find_elements(
        By.XPATH,
        ".//*[starts-with(@id, 'productRating_')]//*[normalize-space()]",
    )
    for element in rating_elements:
        text = element.text.strip()
        if text and text[0].isdigit():
            return text
    return "No rating"

def get_product_price(card):
    return card.find_element(
        By.XPATH,
        ".//*[starts-with(normalize-space(), '₹')][1]",
    ).text.strip()

def flipkartscrap(product):
    wait = WebDriverWait(driver, 15)
    search_url = f"https://www.flipkart.com/search?q={quote_plus(product)}"
    driver.get(search_url)

    try:
        wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//div[@data-id]")
            )
        )

        results = []
        cards = driver.find_elements(By.XPATH, "//div[@data-id]")

        for card in cards:
            if len(results) == 5:
                break

            try:
                name = get_product_name(card)
                rating = get_product_rating(card)
                price = get_product_price(card)
                results.append((name, rating, price))
            except Exception:
                continue

        if not results:
            print("Product not found")
            return

        for index, (name, rating, price) in enumerate(results, start=1):
            print(f"{index}. Name: {name}")
            print(f"   Rating: {rating}")
            print(f"   Price: {price}")
            print()
    except Exception:
        print("Product not found")

flipkartscrap("laptop")
driver.quit()
