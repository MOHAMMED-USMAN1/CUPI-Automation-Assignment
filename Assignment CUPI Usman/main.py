import os
import time
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import *
from webdriver_manager.chrome import ChromeDriverManager

# Create screenshot folder
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

# Chrome Setup
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 30)

try:
    # 1️⃣ Open Flipkart
    driver.get("https://www.flipkart.com")

    # 2️⃣ Close popup
    try:
        close_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'✕')]"))
        )
        close_btn.click()
    except:
        pass

    print("Search starting...")

    # 3️⃣ Search
    search_box = wait.until(EC.presence_of_element_located((By.NAME, "q")))
    search_box.send_keys("Bluetooth Speakers")
    search_box.send_keys(Keys.RETURN)

    wait.until(EC.presence_of_element_located((By.XPATH, "//div[@data-id]")))
    print("Search completed.")

    # 4️⃣ Click Brand section
    try:
        brand_section = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[text()='Brand']"))
        )
        brand_section.click()
        time.sleep(2)
    except:
        print("Brand section not clickable.")

    # 5️⃣ Click boAt label directly (not checkbox input)
    try:
        boat_label = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//label[contains(.,'boAt')]"))
        )
        boat_label.click()
        print("boAt clicked successfully.")
        time.sleep(3)
    except:
        print("boAt not found.")
    
    # 6️⃣ Apply 4★ & above
    rating = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'4★ & above')]"))
    )
    rating.click()
    print("Rating applied.")
    time.sleep(3)

    # 7️⃣ Sort Low to High
    sort_option = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'Price -- Low to High')]"))
    )
    sort_option.click()
    print("Sorted Low to High.")
    time.sleep(3)

    # 8️⃣ Open First Product
    first_product = wait.until(
        EC.presence_of_element_located((By.XPATH, "(//div[@data-id]//a)[1]"))
    )
    product_link = first_product.get_attribute("href")
    driver.get(product_link)
    print("Product page opened.")
    time.sleep(3)

    # 9️⃣ Click Add to Cart (on product page)
    try:
        add_to_cart = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(.,'Add to cart')]"))
        )
        add_to_cart.click()
        print("Add to Cart clicked.")
        time.sleep(3)
    except:
        print("add to cart not functioning")
        driver.quit()
        sys.exit()   # STOP SCRIPT IMMEDIATELY

    # 🔟 Now open cart URL
    driver.get("https://www.flipkart.com/viewcart?exploreMode=TRUE&preference=FLIPKART")
    print("Cart page opened.")
    time.sleep(3)

    # 1️⃣1️⃣ Click cart icon
    cart_icon = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'viewcart')]"))
    )
    cart_icon.click()
    print("Cart icon clicked.")
    time.sleep(3)

    # 1️⃣2️⃣ Screenshot
    driver.save_screenshot("screenshots/cart_result.png")
    print("Screenshot saved.")

except Exception as e:
    print("Unexpected error:", e)

finally:
    driver.quit()
