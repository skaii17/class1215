

import time

from selenium import webdriver
from selenium.webdriver.common.by import By


driver=webdriver.Chrome() #opens browser
driver.maximize_window() #maximize the window
driver.get("https://demoblaze.com/") #navigate to the website

login_nav = driver.find_element (By.LINK_TEXT,"Log in") #find the login button
login_nav.click()
time.sleep(3)  # Wait for login to complete
username = driver.find_element(By.ID,"loginusername")
username.send_keys("testmorning") # enter username
password = driver.find_element(By.ID, "loginpassword")
password.send_keys("test123") #enter password
login_button = driver.find_element(By.XPATH,'//*[@id="logInModal"]/div/div/div[3]/button[2]')
login_button.click()
time.sleep(3) #wait for login to complete
driver.quit() #closes the browser


