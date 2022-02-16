import sys
sys.path.append(r'D:\pythoncode')  # 把Python代码的工程的路径添加到 系统环境变量里面
PYTHONPATH = r'D:\pythoncode\GUI自动化'  # 把自定义包的路径声明进来

import os
from configparser import ConfigParser
from POM.common.doConf import DoConf
from POM.common.PATH import *
from POM.driven.driven01 import Driven  # 启动测试脚本的文件
from POM.common.reporter01 import Reporter   # 生成测试报告的文件
from POM.common.send_Email import send_email # 发送文件的方法
from POM.common.zip import zipDir        #解压的方法
import time



class WoniuSalesCI():
    def __init__(self):
        self.file_path = os.path.join(CONF_PATH, 'ticket.ini')    # 调用DOconf方法读取ini
        self.dc = DoConf(self.file_path)
        self.drivern = Driven()
        self.report = Reporter()


        # 获取ini文件里的各个值
        self.code = self.dc.get_value('ci','code')    # 代码存放目录
        self.tomcat = self.dc.get_value('ci','tomcat')    # tomcat目录
        self.svn_url = self.dc.get_value('ci','svn')    # svn地址
        self.jm = self.dc.get_value('ci','jmeter')    # jmeter的bin目录
        self.db_uname = self.dc.get_value('projectBD','user')    # 数据库用户名
        self.db_pwd = self.dc.get_value('projectBD','pwd')    # 数据库密码
        self.db_host = self.dc.get_value('projectBD','host')    # 数据库host地址
        self.db_port = self.dc.get_value('projectBD','port')    # 数据库端口号
        self.db_dbname = self.dc.get_value('projectBD','db_name')    # 数据库名字
        self.jmeter_file = self.dc.get_value('ci','jmeter_file')    # jmeter测试脚本地址
        self.jmeter_result = self.dc.get_value('ci','jmeter_result')    # jmeter结果集地址
        self.jmeter_reporter = self.dc.get_value('ci','jmeter_reporter')    # jmeter测试报告地址


    def svn(self):
        # 首次加载，使用checkout
        if not os.path.exists(self.code):
            os.system(f'svn checkout {self.svn_url} {self.code} --username lmd --password lmd123')   # 把代码更新到本地

        # 后续使用，直接update
        else:
            os.system(f'svn update {self.code} --username lmd --password lmd123')

    def build(self):
        # 调用ant命令完成项目构建（ant命令需要创建环境变量）
        if os.path.exists(f'{self.code}\\build.xml'):   # 判断代码存放的目录下是否有build.xml文件
            os.system(f'ant -f {self.code}\\build.xml')    # 利用ant命令对当前源代码进行构建（build.xml是ant专属的定义指令集）
        else:
            print('指定的build.xml文件不存在，请确认')

    def deploy(self):   # 部署woniusales.war到tomcat中
        # 先停止tomcat
        # os.environ["CATALINA_HOME"] = "D:\\tomcat\\apache-tomcat-8.0.47"   # 配置Catalina的环境变量 全局 针对当前代码有效
        os.system(f'start /b {self.tomcat}\\bin\shutdown.bat')
        time.sleep(5)
        # 删除 老版本的文件和目录
        os.system(f'del /S /Q {self.tomcat}\\webapps\\woniusales.war')   # /S /Q强制静默删除，windows的命令；先删除老版本的压缩包再删除解压后的文件夹
        os.system(f'rmdir /S /Q {self.tomcat}\\webapps\\woniusales')
        # 将新版本复制到webapps
        os.system(f'copy {self.code}\\woniusales.war {self.tomcat}\\webapps\\woniusales.war') # windows里面的copy命令
        # 启动tomcat
        os.system(rf'start /b {self.tomcat}\bin\startup.bat')
        time.sleep(30)
        # 修改db.properties配置文件
        db = f"""db_url=jdbc:mysql://{self.db_host}:{self.db_port}/{self.db_dbname}?useUnicode=true&characterEncoding=utf8
        db_username={self.db_uname}
        db_password={self.db_pwd}
        db_driver=com.mysql.jdbc.Driver
        """
        with open(f'{self.tomcat}\\webapps\\woniusales\\WEB-INF\\classes\\db.properties','w',encoding='utf8') as f:
            f.write(db)
        os.system(f'{self.tomcat}\\bin\shutdown.bat')
        time.sleep(8)
        os.system(rf'start /b {self.tomcat}\bin\startup.bat')
        time.sleep(20)

    def jenkins_db(self):
        """
        用于jenkins持续集成修改db文件的函数，在jenkins里面直接使用批处理命令调用
        :return:
        """
        db = f"""db_url=jdbc:mysql://{self.db_host}:{self.db_port}/{self.db_dbname}?useUnicode=true&characterEncoding=utf8 
                db_username={self.db_uname}
                db_password={self.db_pwd}
                db_driver=com.mysql.jdbc.Driver
                    """
        with open(f'{self.tomcat}\\webapps\\woniusales\\WEB-INF\\classes\\db.properties', 'w', encoding='utf8') as f:
            f.write(db)
        os.system(f'{self.tomcat}\\bin\shutdown.bat')
        time.sleep(8)
        os.system(rf'start /b {self.tomcat}\bin\startup.bat')
        time.sleep(20)


    def jmeter(self):   # 用于调用jmeter无界面启动性能测试脚本并生成结果集和测试报告
        os.system(f'{self.jm}\\jmeter.bat -n -t {self.jmeter_file} -l {self.jmeter_result} -e -o {self.jmeter_reporter}')

    def start(self):
        self.svn()
        self.build()
        self.deploy()
        self.drivern.driver('login')
        self.report.generate_reporter()
        self.report.clear_db()
        zipDir(r'D:\pythoncode\GUI自动化\POM\img','img.zip')
        send_email()


        # self.jmeter()







if __name__ == '__main__':
    ws = WoniuSalesCI()
    ws.start()
    # ws.jenkins_db()