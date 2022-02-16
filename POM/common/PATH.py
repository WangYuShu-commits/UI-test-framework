import os

BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # D:\pythoncode\GUI\POM
DATA_PATH = os.path.join(BASE_PATH,'data') # D:\pythoncode\GUI\POM\data
ACTION_PATH = os.path.join(BASE_PATH,'action') # D:\pythoncode\GUI\POM\action
BUSINESS_PATH = os.path.join(BASE_PATH,'business') # D:\pythoncode\GUI\POM\business
CASE_PATH = os.path.join(BASE_PATH,'case') # D:\pythoncode\GUI\POM\case
COMMON_PATH = os.path.join(BASE_PATH,'common') # D:\pythoncode\GUI\POM\common
DRIVEN_PATH = os.path.join(BASE_PATH,'driven') # D:\pythoncode\GUI\POM\driven
CONF_PATH = os.path.join(BASE_PATH,'conf') # D:\pythoncode\GUI\POM\driven
IMG_PATH = os.path.join(BASE_PATH,'img') # D:\pythoncode\GUI\POM\driven
REPORTER_PATH = os.path.join(BASE_PATH,'reporter') # D:\pythoncode\GUI\POM\reporter1
COMMEN_REPORT_PATH = os.path.join(BASE_PATH,'commen_report') # D:\pythoncode\GUI\POM\commen_report
STATIC_PATH = COMMEN_REPORT_PATH + '\static'
OPCV_PATH = os.path.join(IMG_PATH, 'opcv_path')

if __name__ == '__main__':
    print(BASE_PATH)
    print(CONF_PATH)