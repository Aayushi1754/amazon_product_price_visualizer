from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import matplotlib.pyplot as plt

product=input("Enter product you need to search for")
driver=webdriver.Chrome()
driver.get("https://www.amazon.in")
time.sleep(1)
wait = WebDriverWait(driver, 10)
search_box=driver.find_element(By.XPATH,"//input[@type='text' and @id='twotabsearchtextbox']")
search_box.send_keys(product)
search_button=driver.find_element(By.XPATH,"//input[@id='nav-search-submit-button' and @type='submit']")
search_button.click()
items = driver.find_elements(By.XPATH, "//div[@data-component-type='s-search-result']")[:5]
names=[]
prices=[]
count = 1
for item in items:
    if count > 5:
        break
    try:
        name = item.find_element(By.TAG_NAME, "h2").text
        price = item.find_element(By.CLASS_NAME, "a-price-whole").text
        names.append(name)
        prices.append(price)
        print(count, ".", name)
        print("Price: ₹", price)
        print()
        count = count + 1
    except:
        continue

driver.quit()
short_names = []
for name in names:
    if len(name) > 10:
        short_names.append(name[:9] + "...")
    else:
        short_names.append(name)

plt.figure(figsize=(10, 6))
plt.bar(short_names, prices, color='skyblue')
plt.title("Prices of First 5 Laptops on Amazon")
plt.xlabel("Laptop Names")
plt.ylabel("Price (₹)")
plt.xticks(rotation=30, ha='right')  
plt.show()



