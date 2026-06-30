# Price Sniper - revised version
# NOTE: Includes additional diagnostics for Micro Center, Best Buy, and Newegg.

import streamlit as st
import pandas as pd
import traceback
import re

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import quote_plus

st.set_page_config(page_title="Price Sniper", page_icon="🎯", layout="wide")

st.markdown("""
<style>
div[data-testid="stMetric"]{
    border-radius:20px;
    padding:15px;
    box-shadow:0 0 20px rgba(124,58,237,.5);
}
</style>
""", unsafe_allow_html=True)

st.title("🎯 Ultimate Price Sniper")

with st.form("search_form"):
    product = st.text_input("Product")
    submitted = st.form_submit_button("Search")

if submitted and product:

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    driver = webdriver.Chrome(options=options)

    try:
        driver.execute_script(
            "Object.defineProperty(navigator,'webdriver',{get:()=>undefined})"
        )
    except:
        pass

    prices = {}

    def flipkart():
        try:
            driver.get(f"https://www.flipkart.com/search?q={quote_plus(product)}")
            wait = WebDriverWait(driver,15)

            el = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH,"(//div[@data-id]//*[contains(text(),'₹')])[1]")
                )
            )

            price = int(el.text.replace("₹","").replace(",",""))
            usd = price / 95.25
            prices["Flipkart"] = usd
            st.success(f"Flipkart: ${usd:.2f}")
        except:
            st.error(traceback.format_exc())

    def microcenter():
        try:
            driver.get(
                f"https://www.microcenter.com/search/search_results.aspx?Ntt={quote_plus(product)}"
            )

            st.write(driver.current_url)
            st.write(driver.title)

            WebDriverWait(driver,20).until(
                lambda d: "search" in d.current_url.lower()
            )

            elems = driver.find_elements(
                By.CSS_SELECTOR,
                "[itemprop='price']"
            )

            if not elems:
                raise Exception("No prices found")

            txt = elems[0].get_attribute("content") or elems[0].text
            price = float(txt.replace("$","").replace(",",""))
            prices["Micro Center"] = price

            st.success(f"Micro Center: ${price:.2f}")
        except:
            st.error(traceback.format_exc())

    def bestbuy():
        try:
            driver.get(
                f"https://www.bestbuy.com/site/searchpage.jsp?st={quote_plus(product)}"
            )

            st.write(driver.current_url)
            st.write(driver.title)

            if "signin" in driver.current_url.lower():
                raise Exception("Redirected to sign-in page")

            elems = driver.find_elements(
                By.CSS_SELECTOR,
                ".priceView-customer-price"
            )

            if not elems:
                raise Exception("No Best Buy price elements found")

            m = re.search(r"\$([\d,]+(?:\.\d+)?)", elems[0].text)

            if not m:
                raise Exception("Price not found")

            price = float(m.group(1).replace(",",""))
            prices["Best Buy"] = price

            st.success(f"Best Buy: ${price:.2f}")
        except:
            st.error(traceback.format_exc())

    def newegg():
        try:
            driver.get(
                f"https://www.newegg.com/p/pl?d={quote_plus(product)}"
            )

            st.write(driver.current_url)
            st.write(driver.title)

            containers = driver.find_elements(
                By.CSS_SELECTOR,
                ".price-current"
            )

            if not containers:
                raise Exception("No Newegg prices found")

            container = containers[0]

            whole = container.find_element(By.TAG_NAME,"strong").text

            sups = container.find_elements(By.TAG_NAME,"sup")
            fraction = sups[0].text if sups else "00"

            price = float(f"{whole}.{fraction}")
            prices["Newegg"] = price

            st.success(f"Newegg: ${price:.2f}")
        except:
            st.error(traceback.format_exc())

    flipkart()
    microcenter()
    bestbuy()
    newegg()

    driver.quit()

    if prices:
        st.subheader("Results")
        df = pd.DataFrame(list(prices.items()), columns=["Store","Price"])
        st.dataframe(df)

        winner = min(prices, key=prices.get)
        st.success(f"🏆 Best deal: {winner} - ${prices[winner]:.2f}")
