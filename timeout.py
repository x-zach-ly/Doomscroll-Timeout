from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Firefox()

driver.get("https://www.youtube.com/shorts/")

time.sleep(5)

start_time = time.time()
print(f"Time start at {start_time}")

end_time = time.time()

video = driver.find_element(By.CLASS_NAME, "ytp-large-play-button")
video.click()

while(end_time - start_time < (60 * 30)):
    print(f"Time elapsed is: {end_time - start_time}")
    end_time = time.time()

driver.quit()