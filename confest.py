import time
from selenium import webdriver
from selenium.webdriver.common.by import By
# Import explicit wait tools
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

# 1. Setup the driver
driver = webdriver.Chrome()

try:
    # 2. Open Flipkart and maximize
    driver.get("https://www.flipkart.com")
    driver.maximize_window()

    # --- Create a Wait object (10-second max wait) ---
    wait = WebDriverWait(driver, 10)

    # 3. Find search box, type, and submit
    # Note: A login modal on Flipkart might still appear.
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("iphone 15 pro max")
    search_box.submit()

    # 4. Get main page handle
    main_page = driver.current_window_handle
    print(f"Main page = {main_page}")

    # 5. Click the specific product
    # --- FIX 1: Wait for the product link to be clickable ---
    product_link_xpath = "//div[normalize-space()='Apple iPhone 15 Pro Max (Blue Titanium, 256 GB)']"
    product_link = wait.until(EC.element_to_be_clickable((By.XPATH, product_link_xpath)))
    product_link.click()

    # 6. Switch to the new tab
    # Wait for the new window to open
    wait.until(EC.number_of_windows_to_be(2))
    
    all_pages = driver.window_handles
    for page in all_pages:
        if page != main_page:
            driver.switch_to.window(page)
            print("Switched to new tab")
            break

    # 7. Print new tab's URL
    print(driver.current_url)

    # 8. Click "Add to cart"
    # --- FIX 2: Wait for the "Add to cart" button to be clickable ---
    # --- FIX 3: Changed XPath to the more common 'ADD TO CART' (all caps) ---
    cart_button_xpath = "//button[text()='ADD TO CART']"
    cart_button = wait.until(EC.element_to_be_clickable((By.XPATH, cart_button_xpath)))
    cart_button.click()
    
    print("Clicked 'Add to cart' successfully!")

    # Give a moment to see the action
    time.sleep(3)

except TimeoutException:
    print("Error: A step timed out. The element was not found in time.")
except Exception as e:
    print(f"An error occurred: {e}")

finally:
    # 10. Clean up
    print("Script finished. Closing browser.")
    driver.quit()