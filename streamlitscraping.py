import streamlit as st
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import quote_plus

# --- 1. UI Setup ---
st.set_page_config(page_title="Price Sniper", page_icon="🎯", layout="wide")

st.markdown("<h1 style='text-align: center;'>🎯 Ultimate Price Sniper</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: gray;'>Find the absolute lowest prices across the web in seconds.</h4>", unsafe_allow_html=True)
st.divider()

# --- 2. Search Input ---
with st.form("search_form"):
    # Replaces the standard input()
    product = st.text_input("📦 Enter the product you want to search for:", placeholder="e.g., RTX 4090, Ryzen 7 7800X3D...")
    submitted = st.form_submit_button("Search for Deals 🚀", use_container_width=True)

# --- 3. Execution & Scraping ---
if submitted:
    if not product:
        st.warning("⚠️ Please enter a product name first!")
    else:
        # We initialize the driver and dictionary here so they reset cleanly on every search
        options = webdriver.ChromeOptions()
        options.add_argument('--headless') # Runs Chrome in the background
        driver = webdriver.Chrome(options=options)
        
        dict1 = {}

        # --- YOUR EXACT SCRAPING LOGIC ---
        def flipkartscrap(product):
            wait = WebDriverWait(driver, 15)
            search_url = f"https://www.flipkart.com/search?q={quote_plus(product)}"
            driver.get(search_url)

            try:
                price_element = wait.until(
                    EC.presence_of_element_located(
                        (
                            By.XPATH,
                            "(//div[@data-id]//*[contains(text(), '₹') and not(self::span)])[1]",
                        )
                    )
                )
                price_text = price_element.text
                price = int(price_text.replace("₹", "").replace(",", "").strip())
                st.write(f"✅ Flipkart found! Price: ${price/95.25:.2f}")
                dict1["Flipkart"]=float(f"{price/95.25:.2f}")
            except Exception:
                st.error("❌ Product not found on Flipkart")

        def microcenterscrap(product):
            wait = WebDriverWait(driver, 20)
            search_url = f"https://www.microcenter.com/search/search_results.aspx?Ntt={quote_plus(product)}"
            driver.get(search_url)

            try:
                wait.until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, ".product_wrapper")
                    )
                )

                price_element = driver.find_element(
                    By.XPATH,
                    "//span[@itemprop='price']"
                )

                price_text = (
                    price_element.get_attribute("content")
                    or price_element.text
                )
                price_text =price_text.replace("Our price", "").replace("$","").replace(",","").replace("\n","")
                price_text = float(price_text)
                st.write(f"✅ Micro Center found! Price: ${price_text:.2f}")
                dict1["Micro Center"]=price_text
            except Exception as e:
                st.error(f"❌ Micro Center Error: {e}")

        def bestbuyscrap(product):
            wait = WebDriverWait(driver, 20)
            search_url = f"https://www.bestbuy.com/site/searchpage.jsp?st={quote_plus(product)}"
            driver.get(search_url)

            try:
                wait.until(
                    EC.presence_of_element_located(
                        (By.CSS_SELECTOR, ".sku-item")
                    )
                )

                price_element = driver.find_element(
                    By.CSS_SELECTOR,
                    ".priceView-customer-price span"
                )

                price_text = price_element.text

                price = float(
                    price_text.replace("$", "")
                              .replace(",", "")
                              .strip()
                )

                st.write(f"✅ Best Buy found! Price: ${price:.2f}")
                dict1["Best Buy"]=float(f"{price:.2f}")
            except Exception as e:
                st.error(f"❌ Best Buy Error: {e}")

        def neweggscrap(product):
            wait = WebDriverWait(driver, 15)
            search_url = f"https://www.newegg.com/p/pl?d={quote_plus(product)}"
            driver.get(search_url)

            try:
                price_element = wait.until(
                    EC.presence_of_element_located(
                        (
                            By.XPATH,
                            "(//li[contains(@class, 'price-current')]//strong)[1]"
                        )
                    )
                )
                price_text = price_element.text
                price = float(price_text.replace("$", "").replace(",", "").strip())
                st.write(f"✅ Newegg found! Price: ${price:.2f}")
                dict1["Newegg"]=float(f"{price:.2f}")
            except Exception:
                st.error("❌ Product not found on Newegg")

        # --- 4. Running the Scrapers ---
        # Using st.status creates a cool expanding terminal-like box while it runs
        with st.status("🕵️‍♂️ Firing up the scraping engines... Please wait!", expanded=True) as status:
            st.write("🔍 Searching Flipkart...")
            flipkartscrap(product)
            
            st.write("🔍 Searching Micro Center...")
            microcenterscrap(product)
            
            # bestbuyscrap(product) # Kept commented out just like your original code
            
            st.write("🔍 Searching Newegg...")
            neweggscrap(product)
            
            status.update(label="Scraping Complete!", state="complete", expanded=False)

        driver.quit()

        # --- 5. Cool Results Dashboard ---
        if dict1:
            st.subheader("📊 Price Breakdown")
            
            # Create interactive metric cards side-by-side
            cols = st.columns(len(dict1))
            for idx, (site, price) in enumerate(dict1.items()):
                cols[idx].metric(label=site, value=f"${price:.2f}")
            
            # Your exact logic for finding the minimum price
            min_price = min(dict1.values())
            site = ""
            for i in dict1:
                if dict1[i] == min_price:
                    site = i
            
            st.divider()
            
            # Big flashy winner announcement
            st.success(f"### 🏆 The Winner is **{site}** at **${min_price:.2f}**!")
            st.balloons() # Triggers cool balloons animation on the screen
            
            # Add a visual bar chart
            st.markdown("#### 📈 Price Comparison Chart")
            df = pd.DataFrame(list(dict1.items()), columns=['Store', 'Price (USD)'])
            st.bar_chart(df.set_index('Store'), color="#ff4b4b")
            
        else:
            st.error("Could not find any prices for this product. Check your search term and try again!")