import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ui import UI

data_path = r"D:\Py for SEO\DAY 50\Data\properties.xlsx"

# ---------- FUNCTIONS ---------- #
def get_value_by_label(label_text):
    try:
        label_element = browser.find_element(
            By.XPATH,
            f"//p[normalize-space(text())='{label_text}']"
        )
        value_element = label_element.find_element(
            By.XPATH,
            "../../div[@class='kt-base-row__end kt-unexpandable-row__value-box']/p"
        )
        return value_element.text.strip()
    except Exception:
        return "Not available"

# ---------- INPUT ----------
ui_instance = UI()
property_type, city, price = ui_instance.start() 

if not property_type: 
    print("Window closed. Exiting script.")
    exit()
else:
    print(f"property_type: {property_type}, city: {city}, price: {price}")

# ---------- SETUP ----------
firefox_driver = r"C:\Users\RYCOM10818\Downloads\Compressed\geckodriver.exe"
bridge = Service(executable_path=firefox_driver)
browser = webdriver.Firefox(service=bridge)
wait = WebDriverWait(browser, 10)

# ---------- URL ----------
type_map = {
    "Apartment": "buy-apartment",
    "House": "buy-villa",
    "Plain Field": "buy-old-house"
}
if property_type not in type_map:
    print("Unsupported property type selected.")
    browser.quit()
    exit()

url = fr"https://divar.ir/s/{city}/{type_map[property_type]}"
print(f"Navigating to: {url}")
browser.get(url)

# ---------- PRICE FILTER ----------
try:
    wait.until(EC.presence_of_element_located((By.ID, "price-minimum"))).send_keys("1")
    maximum_price_field = browser.find_element(By.ID, "price-maximum")
    time.sleep(1)
    maximum_price_field.send_keys(f"{price}")
    maximum_price_field.send_keys(Keys.ENTER)
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "kt-post-card__title")))
except Exception as e:
    print(f"Error applying filters: {e}")
    browser.quit()
    exit()

# ---------- LOAD EXISTING DATA ----------
try:
    properties_df = pd.read_excel(data_path)
except FileNotFoundError:
    properties_df = pd.DataFrame(columns=["property_url", "property_name", "property_price",
                                         "property_size", "property_year", "property_rooms", "property_floor"])

# ---------- SCRAPING LOOP ----------
while True:
    try:
        targets = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "kt-post-card__title")))
        if not targets:
            print("No ads found.")
            break

        for index in range(len(targets)):
            try:
                targets = browser.find_elements(By.CLASS_NAME, "kt-post-card__title")
                targets[index].click()

                wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
                property_url = browser.current_url
                property_name = browser.find_element(By.TAG_NAME, "h1").text

                if property_url in properties_df["property_url"].values:
                    print(f"Skipping duplicate: {property_name}")
                    browser.back()
                    continue

                property_size = browser.find_element(By.XPATH, "//table[1]/tbody/tr/td[1]").text
                property_year = browser.find_element(By.XPATH, "//table[1]/tbody/tr/td[2]").text
                property_rooms = browser.find_element(By.XPATH, "//table[1]/tbody/tr/td[3]").text
                property_price = get_value_by_label("قیمت کل")
                property_floor = get_value_by_label("طبقه")
                new_row = {
                    "property_url": property_url,
                    "property_name": property_name,
                    "property_price": property_price,
                    "property_size": property_size,
                    "property_year": property_year,
                    "property_rooms": property_rooms,
                    "property_floor": property_floor
                }

                properties_df = pd.concat([properties_df, pd.DataFrame([new_row])], ignore_index=True)
                print(f"Added: {property_name}")

                properties_df.drop_duplicates(subset=["property_url"], inplace=True)
                properties_df.to_excel(data_path, index=False)
                browser.back()
                time.sleep(2)

            except Exception as e:
                print(f"Error with ad {index}: {e}")
                browser.back()
                time.sleep(2)
                continue
        break
    except Exception as e:
        print(f"Error: {e}")
        break

print("Scraping finished. Closing browser in 3 seconds...")
time.sleep(3)
browser.quit()
