# import time
#
# from selenium import webdriver
# driver = webdriver.Chrome()
# driver.get('http://192.168.0.152:3006/app')
# driver.maximize_window()
#
# name = driver.find_element('id', 'email')
# name.send_keys("961537757@qq.com")
# pwd = driver.find_element('id', 'password')
# pwd.send_keys("liumengdong")
# login = driver.find_element('id', 'login')
# login.click()
# time.sleep(8)
# x = driver.find_element('xpath', '/html/body/div[2]/div/div[2]/div/i')
# x.click()
# touxiang = driver.find_element('xpath', '//div[@class="dsm-c-avatar avatar"]')
# touxiang.click()
# rumen = driver.find_element('link text', '快速入门')
# rumen.click()
# time.sleep(3)
# start = driver.find_element('xpath', '//*[@id="app"]/div/div/div/div[1]/div[3]/button')
#
# start.click()



from pymouse import PyMouse
from pykeyboard import PyKeyboard


mouse = PyMouse()
mouse.click(34, 36, 1)
