import paramiko
import os,time
from POM.common.doConf import DoConf
from POM.common.PATH import *
from POM.driven.driven01 import Driven  # 启动测试脚本的文件
from POM.common.reporter01 import Reporter   # 生成测试报告的文件
from POM.common.send_Email import send_email # 发送文件的方法
from POM.common.zip import zipDir        #解压的方法




class Linux_cl():
    def __init__(self):
        # 建立与测试服务器的连接，192.168.16.24为linux服务器的IP地址
        self.transport = paramiko.Transport(('192.168.16.24',22))
        self.transport.connect(username='root',password='lmd123')

        # 实例化ssh对象，便于执行命令
        self.ssh = paramiko.SSHClient()
        self.ssh._transport = self.transport
        self.sftp = paramiko.SFTPClient.from_transport(self.transport)
        self.file_path = os.path.join(CONF_PATH, 'ticket.ini')  # 调用DOconf方法读取ini
        self.dc = DoConf(self.file_path)
        self.drivern = Driven()
        self.report = Reporter()
        self.code = self.dc.get_value('ci', 'code')  # 代码存放目录
        self.tomcat = self.dc.get_value('linuxCL', 'tomcat')  # linux下的tomcat目录
        self.svn_url = self.dc.get_value('ci', 'svn')  # svn地址
        self.jm = self.dc.get_value('ci', 'jmeter')  # jmeter的bin目录
        self.db_uname = self.dc.get_value('projectBDLINUX', 'user')  # 数据库用户名
        self.db_pwd = self.dc.get_value('projectBDLINUX', 'pwd')  # 数据库密码
        self.db_host = self.dc.get_value('projectBDLINUX', 'host')  # 数据库host地址
        self.db_port = self.dc.get_value('projectBDLINUX', 'port')  # 数据库端口号
        self.db_dbname = self.dc.get_value('projectBDLINUX', 'db_name')  # 数据库名字


    def svn(self):
        # 首次加载，使用checkout
        if not os.path.exists(self.code):
            os.system(f'svn checkout {self.svn_url} {self.code} --username lmd --password lmd123')  # 把代码更新到本地

        # 后续使用，直接update
        else:
            os.system(f'svn update {self.code} --username lmd --password lmd123')

    def build(self):
        # 调用ant命令完成项目构建（ant命令需要创建环境变量）
        if os.path.exists(f'{self.code}\\build.xml'):  # 判断代码存放的目录下是否有build.xml文件
            os.system(f'ant -f {self.code}\\build.xml')  # 利用ant命令对当前源代码进行构建（build.xml是ant专属的定义指令集）
        else:
            print('指定的build.xml文件不存在，请确认')

    def deploy(self):
        # 先停止tomcat服务
        self.ssh.exec_command(f'source /etc/profile;{self.tomcat}/bin/shutdown.sh')
        time.sleep(5)
        # 先删除老版本的压缩包再删除解压后的文件夹
        self.ssh.exec_command(f'rm -f {self.tomcat}/webapps/wdor.war')
        self.ssh.exec_command(f'rm -rf {self.tomcat}/webapps/wdor')
        # 将新版本从windows传输到webapps里面-->使用sftp.put
        self.sftp.put(f'{self.code}\\wdor.war',f'{self.tomcat}/webapps/wdor.war')
        time.sleep(8)
        self.ssh.exec_command(f'source /etc/profile;{self.tomcat}/bin/startup.sh')
        time.sleep(6)
        self.ssh.exec_command(f'ls {self.tomcat}/webapps')  # 上传完后ls命令用一下 避免没有自动解压
        # 修改db.properties配置文件，先删除已有的，再上传我们已经配置好的
        self.ssh.exec_command('rm -f /opt/apache-tomcat-9.0.13/webapps/wdor/WEB-INF/classes/db.properties')
        self.sftp.put(f'{self.code}\\db.properties',f'{self.tomcat}/webapps/wdor/WEB-INF/classes/db.properties')

        self.ssh.exec_command("kill -9 `ps aux|grep tomcat|grep -v 'grep'|awk '{print $2}'`")

        self.ssh.exec_command(f'source /etc/profile;{self.tomcat}/bin/startup.sh')
        # self.ssh.exec_command('sh /opt/apache-tomcat-9.0.13/bin/startup.sh')

        time.sleep(120)
    def start(self):
        self.svn()
        self.build()
        self.deploy()
        self.drivern.driver('login')
        self.report.generate_reporter()
        self.report.clear_db()
        zipDir(r'D:\pythoncode\GUI自动化\POM\img', 'img.zip')
        send_email()
    def test(self):
        print((f'sh {self.tomcat}/bin/startup.sh'))

if __name__ == '__main__':
    ws = Linux_cl()
    ws.start()
    # ws.test()