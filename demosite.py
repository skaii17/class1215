import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome() #opens browser
driver.maximize_window() #maximize the window
driver.get("https://demo.automationtesting.in/Register.html") # navigate to the website

firstname = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[1]/div[1]/input')
firstname.send_keys("Sanskriti") # enter first name
time.sleep(2)
lastname = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[1]/div[2]/input')
lastname.send_keys("Shrestha") # enter last name
time.sleep(2) # Wait for the page to load
address = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[2]/div/textarea')
address.send_keys("Kalanki") # enter address
time.sleep(2) # Wait for the page to load
emailaddress = driver.find_element(By.XPATH,'//*[@id="eid"]/input')
emailaddress.send_keys('test@123')
time.sleep(2)

phone = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[4]/div/input')
phone.send_keys('1234567890')
time.sleep(2)

gender_male = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[5]/div/label[1]/input')
gender_male.click() # select

hobbies_cricket = driver.find_element(By.XPATH,'//*[@id="checkbox1"]')
hobbies_cricket.click() # select
time.sleep(2)
hobbies_movies= driver.find_element(By.XPATH,'//*[@id="checkbox2"]')
hobbies_movies.click() # select
time.sleep(2)

languages = driver.find_element(By.XPATH,'//*[@id="msdd"]')
languages.click() # click to open the dropdown
languages_select = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[7]/div/multi-select/div[2]/ul/li[2]/a')
languages_select.click()
time.sleep(2) # Wait for the dropdown to open

skills = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[8]/label')
skills.click()
time.sleep(2)
skills_select= driver.find_element(By.XPATH,'//*[@id="Skills"]/option[2]')
skills_select.click()
time.sleep(2)
# click to open the dropdown

country =driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[9]/label')
country.click() # click to open the dropdown
select_country = driver.find_element(By.XPATH,'//*[@id="countries"]')
select_country.click() # click to open the dropdown
time.sleep(2)


selectcountry_select = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[10]/div/span/span[1]/span')
selectcountry_select.click()
countryname_option = driver.find_element(By.XPATH,'//*[@id="country"]/option[6]')
countryname_option.click() # click to open the dropdown
time.sleep(2)

dateofbirth_year = driver.find_element(By.XPATH,'//*[@id="yearbox"]')
dateofbirth_year.click() # click to open the dropdown
dateofbirth_option = driver.find_element(By.XPATH,'//*[@id="yearbox"]/option[2]')
dateofbirth_option.click()
time.sleep(2)

dateofbirthmonth = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[11]/div[2]/select')
dateofbirthmonth.click() # click to open the dropdown
dateofbirthmonth_option = driver.find_element(By.XPATH,'//*[@id="basicBootstrapForm"]/div[11]/div[2]/select/option[3]')
dateofbirthmonth_option.click()
time.sleep(3)

dateofbirthday = driver.find_element(By.XPATH,'//*[@id="daybox"]')
dateofbirthday.click() # click to open the dropdown
dateofbirthday_option = driver.find_element(By.XPATH,'//*[@id="daybox"]/option[3]')
dateofbirthday_option.click()
time.sleep(3)

password = driver.find_element(By.XPATH,'//*[@id="firstpassword"]')
password.send_keys('test123') # enter password
time.sleep(2)
confirm_password = driver.find_element(By.XPATH,'//*[@id="secondpassword"]')
confirm_password.send_keys('test123') # enter confirm password
time.sleep(2)
driver.quit() #closes the browser