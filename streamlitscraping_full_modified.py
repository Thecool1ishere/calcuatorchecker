
import streamlit as st
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import quote_plus
import re

# --- UI Setup ---
st.set_page_config(page_title="Price Sniper", page_icon="🎯", layout="wide")

st.markdown("""
<style>
.main {
    background: linear-gradient(135deg,#0f172a,#1e293b,#312e81);
}
div[data-testid="stMetric"] {
    background: linear-gradient(135deg,#1e3a8a,#7c3aed);
    border-radius: 20px;
    padding: 20px;
    box-shadow: 0 0 20px rgba(124,58,237,.5);
}
.stButton button {
    background: linear-gradient(90deg,#00c6ff,#0072ff);
    color:white;
    border:none;
    border-radius:15px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;'>🎯 Ultimate Price Sniper</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align:center;color:gray;'>Find the absolute lowest prices across the web in seconds.</h4>", unsafe_allow_html=True)
st.divider()

with st.form("search_form"):
    product = st.text_input(
        "📦 Enter the product you want to search for:",
        placeholder="e.g., RTX 4090, Ryzen 7 7800X3D..."
    )
    submitted = st.form_submit_button("Search for Deals 🚀", use_container_width=True)

if submitted:
    if not product:
        st.warning("⚠️ Please enter a product name first!")
    else:
        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")

        driver = webdriver.Chrome(options=options)
        dict1 = {}

        def flipkartscrap(product):
            wait = WebDriverWait(driver, 15)
            driver.get(f"https://www.flipkart.com/search?q={quote_plus(product)}")

            try:
                price_element = wait.until(
                    EC.presence_of_element_located(
                        (By.XPATH, "(//div[@data-id]//*[contains(text(),'₹') and not(self::span)])[1]")
                    )
                )

                price = int(
                    price_element.text.replace("₹", "").replace(",", "").strip()
                )

                usd = price / 95.25
                st.write(f"✅ Flipkart found! Price: ${usd:.2f}")
                dict1["Flipkart"] = float(f"{usd:.2f}")
            except Exception:
                st.error("❌ Product not found on Flipkart")

        def microcenterscrap(product):
            wait = WebDriverWait(driver, 20)
            driver.get(
                f"https://www.microcenter.com/search/search_results.aspx?Ntt={quote_plus(product)}"
            )

            try:
                wait.until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, "[data-productid]")
                    )
                )

                price_element = wait.until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, "[itemprop='price']")
                    )
                )

                price_text = (
                    price_element.get_attribute("content")
                    or price_element.text
                )

                price = float(
                    price_text.replace("$", "").replace(",", "").strip()
                )

                st.write(f"✅ Micro Center found! Price: ${price:.2f}")
                dict1["Micro Center"] = price

            except Exception as e:
                st.error(f"❌ Micro Center Error: {e}")

        def bestbuyscrap(product):
            wait = WebDriverWait(driver, 20)
            driver.get(
                f"https://www.bestbuy.com/site/searchpage.jsp?st={quote_plus(product)}"
            )

            try:
                wait.until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, ".sku-item")
                    )
                )

                price_element = wait.until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, ".priceView-customer-price")
                    )
                )

                match = re.search(
                    r"\$([\d,]+(?:\.\d+)?)",
                    price_element.text
                )

                if not match:
                    raise Exception("Price not found")

                price = float(match.group(1).replace(",", ""))

                st.write(f"✅ Best Buy found! Price: ${price:.2f}")
                dict1["Best Buy"] = price

            except Exception as e:
                st.error(f"❌ Best Buy Error: {e}")

        def neweggscrap(product):
            wait = WebDriverWait(driver, 15)
            driver.get(f"https://www.newegg.com/p/pl?d={quote_plus(product)}")

            try:
                container = wait.until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, ".price-current")
                    )
                )

                whole = container.find_element(By.TAG_NAME, "strong").text
                fraction = container.find_element(By.TAG_NAME, "sup").text

                price = float(f"{whole}.{fraction}")

                st.write(f"✅ Newegg found! Price: ${price:.2f}")
                dict1["Newegg"] = price

            except Exception:
                st.error("❌ Product not found on Newegg")

        progress = st.progress(0)

        with st.status("🕵️‍♂️ Firing up the scraping engines... Please wait!", expanded=True) as status:

            st.write("🔍 Searching Flipkart...")
            progress.progress(25)
            flipkartscrap(product)

            st.write("🔍 Searching Micro Center...")
            progress.progress(50)
            microcenterscrap(product)

            st.write("🔍 Searching Best Buy...")
            progress.progress(75)
            bestbuyscrap(product)

            st.write("🔍 Searching Newegg...")
            progress.progress(100)
            neweggscrap(product)

            status.update(label="Scraping Complete!", state="complete", expanded=False)

        driver.quit()

        if dict1:
            st.subheader("📊 Price Breakdown")

            cols = st.columns(len(dict1))

            for idx, (site, price) in enumerate(dict1.items()):
                cols[idx].metric(site, f"${price:.2f}")

            min_price = min(dict1.values())

            site = ""
            for i in dict1:
                if dict1[i] == min_price:
                    site = i

            st.divider()

            st.markdown(f"""
            <div style="
            background:linear-gradient(135deg,gold,orange);
            padding:30px;
            border-radius:25px;
            text-align:center;
            font-size:32px;
            font-weight:bold;
            color:black;
            box-shadow:0 0 40px gold;">
            🏆 BEST DEAL FOUND<br>
            {site}<br>
            ${min_price:.2f}
            </div>
            """, unsafe_allow_html=True)

            st.balloons()

            st.markdown("#### 📈 Price Comparison Chart")

            df = pd.DataFrame(
                list(dict1.items()),
                columns=["Store", "Price (USD)"]
            )

            st.bar_chart(df.set_index("Store"))

        else:
            st.error(
                "Could not find any prices for this product. Check your search term and try again!"
            )
