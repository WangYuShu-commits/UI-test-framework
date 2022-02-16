import sys
sys.path.append(r'D:\pythoncode')  # 把Python代码的工程的路径添加到 系统环境变量里面
PYTHONPATH = r'D:\pythoncode\GUI自动化'  # 把自定义包的路径声明进来

import os

import yagmail
from loguru import logger
from GUI.POM.common.PATH import *
from GUI.POM.common.zip import zipDir



# 邮件发送

def send_email():

    yagmail_server = yagmail.SMTP(user="lmdalways@163.com", password="ZMQCBQNDWTNSKIBO", host="smtp.163.com",smtp_ssl=True)
    email_name = ["961537757@qq.com"]
    email_title = ["系统GUI测试报告"]
    # 获取我们要发送的文件的地址
    file_path = os.path.join(COMMON_PATH,'img.zip')
    email_content = ['您好！这是我系统的GUI测试报告！请查收（见附件）']
    email_attachment = [f'{file_path}',]
    yagmail_server.send(to=email_name, subject=email_title, contents=email_content,attachments=email_attachment)
    yagmail_server.close()
    logger.info("邮件发送完毕！")

if __name__ == '__main__':
    send_email()