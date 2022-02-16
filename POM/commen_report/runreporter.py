from flask import Flask
app = Flask(__name__)# 创建对象
from POM.common.PATH import *
import os
@app.route('/idocreport',methods=['get'])

def report():
    temp_li = os.listdir(REPORTER_PATH)
    reportername = temp_li[-2]
    with open(rf'../reporter/{reportername}', mode='r', encoding='utf8') as f:
        content = f.read()
    content1 = content.replace('../img', 'static')
    # html文件内容
    content_html = f'''{content1}'''
    return content_html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=9796, debug=True)     # 调试模式启动