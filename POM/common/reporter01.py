"""
【需求】
    利用html测试报告模板生成测试报告 => html测试报告模板(可以自己使用前端语言去写、也可以网上找)
    “隐性需求”：测试报告最终版需要通过 数据库的方式去实现

【需求分析】
    1、熟悉html测试报告模板
        $变量名 - 需要使用自己的运行结果数据进行替换；
    2、数据从何而来？ =》每条用例运行结果收集
        用例运行结果的数据存放在哪儿比较好：
            数据类型
            文件
            数据库
    3、每条用例运行完成后 需要把测试结果写入数据库；
        数据库的表信息 =》和测试报告需要展示的内容的表信息对应
        CREATE TABLE `reporter1` (
              `id` int(11) NOT NULL AUTO_INCREMENT COMMENT 'id',
              `version` varchar(20) NOT NULL COMMENT '版本',
              `module` varchar(20) NOT NULL COMMENT '模块',
              `testtype` varchar(20) NOT NULL COMMENT '测试类型',
              `caseid` varchar(20) NOT NULL COMMENT '用例编号',
              `casetitle` varchar(200) NOT NULL COMMENT '用例描述',
              `result` varchar(10) NOT NULL COMMENT '测试结果',
              `crt` datetime DEFAULT '1970-01-01 00:00:00' COMMENT '测试时间',
              `times` float DEFAULT '0' COMMENT '运行时长',
              `msg` varchar(500) DEFAULT NULL COMMENT '异常消息',
              `screenshot` varchar(100) DEFAULT NULL COMMENT '错误截图',
              PRIMARY KEY (`id`)
            ) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8;
【思路】
1、实现数据库版本 =》基于现有的数据生成测试报告
    1.1、人为在数据库里面构造几条测试数据
    1.2、实现
        实现表头、总览信息 =》替换对应$开头的变量
        实现每条测试用例数据结果展示  =》 由于有很多条测试用例，所以要用循环进行处理得到多个测试用例运行结果拼接的
        字符串，再用该字符串去替换$test-result
    1.3、替换
        通过文件的形式把template.html读取出来 =》
2、把每条用例运行结果写入数据库；
"""
import sys
sys.path.append(r'D:\pythoncode')  # 把Python代码的工程的路径添加到 系统环境变量里面
PYTHONPATH = r'D:\pythoncode\GUI自动化'  # 把自定义包的路径声明进来

import time
from POM.common.PATH import *
from POM.common.doDatabase import Dodatabase
from flask import Flask
from flask import jsonify
app = Flask(__name__)#创建对象
# from GUI.POM.common.reporter01 import Reporter



class Reporter():
    def __init__(self):
        self.db = Dodatabase()
        self.template_path = os.path.join(CONF_PATH,'template.html')
        self.reportername = ''
    # 生成测试报告
    def generate_reporter(self):
        # 读取template并进行替换
        with open(self.template_path,encoding='utf8') as f:
            content = f.read()#读取文内容，以字符串的形式返回
        # 1、【表头、总览信息】
        #1.1、查询成功、失败、错误数据
        sql = "select result,cast(count(result) as char) from reporter group by result;"
        rest01 = self.db.change_data(sql)  # 列表嵌套字典
        # print(rest01)
        success_num,fail_num,error_num = '0','0','0'
        for dic in rest01:      # success_num这些不一定会有值
            if dic['result'] == '成功':
                success_num = dic['cast(count(result) as char)']
            elif dic['result'] == '失败':
                fail_num = dic['cast(count(result) as char)']
            elif dic['result'] == '错误':
                error_num = dic['cast(count(result) as char)']
        # version = dic['cast(version as char)']
        content = content.replace('$pass-count', success_num)
        content = content.replace('$fail-count', fail_num)
        content = content.replace('$error-count', error_num)



        #1.2、查询版本、日期、开始时间
        sql02 = "select cast(date(crt) as char),cast(crt as char),version from reporter order by id limit 0,1;"
        rest02 = self.db.change_data(sql02)
        # print(rest02)



        version = rest02[0]['version']
        date = rest02[0]['cast(date(crt) as char)']
        start_time = rest02[0]['cast(crt as char)']


        # 读取template并进行替换

        content = content.replace('$test-date', date)
        content = content.replace('$test-version', version)
        content = content.replace('$last-time', start_time)



        # 【每条测试用例明细信息】 =>循环


        sql03 = "select cast(id as char),module,testtype,caseid,casetitle,result,cast(times as char),msg,screenshot from reporter;"
        rest03 = self.db.change_data(sql03)
        # 遍历循环每条用例的结果明细信息，并和html行标签里面的内容进行拼接
        temp = ''
        # print(rest03)
        for dic in rest03:
            if dic['result'] == '成功':
                temp += f'''
                            <tr height="40" > 
                                <td width="7%">{dic['cast(id as char)']}</td>
                                <td width="9%">{dic['module']}</td>
                                <td width="9%">{dic['testtype']}</td>
                                <td width="7%">{dic['caseid']}</td>
                                <td width="20%">{dic['casetitle']}</td>
                                <td width="7%" bgcolor="green">{dic['result']}</td>
                                <td width="16%">{dic['cast(times as char)']}</td>
                                <td width="15%">{dic['msg']}</td>
                                <td width="10%"><a href="../img/{dic['screenshot']}">{dic['screenshot']}</a></td>
                            </tr>\n
                            </tr>\n
                            '''
            elif dic['result'] == '失败':    # 如果失败需要查看失败时的错误截图
                temp += f"""
                            <tr height="40" > 
                                <td width="7%">{dic['cast(id as char)']}</td>
                                <td width="9%">{dic['module']}</td>
                                <td width="9%">{dic['testtype']}</td>
                                <td width="7%">{dic['caseid']}</td>
                                <td width="20%">{dic['casetitle']}</td>
                                <td width="7%" bgcolor="yellow">{dic['result']}</td>
                                <td width="16%">{dic['cast(times as char)']}</td>
                                <td width="15%">{dic['msg']}</td>
                                <td width="10%"><a href="../img/{dic['screenshot']}">{dic['screenshot']}</a></td>
                            </tr>\n
                            """
            elif dic['result'] == '错误':
                temp += f'''
                            <tr height="40" > 
                                <td width="7%">{dic['cast(id as char)']}</td>
                                <td width="9%">{dic['module']}</td>
                                <td width="9%">{dic['testtype']}</td>
                                <td width="7%">{dic['caseid']}</td>
                                <td width="20%">{dic['casetitle']}</td>
                                <td width="7%" bgcolor="red">{dic['result']}</td>
                                <td width="16%">{dic['cast(times as char)']}</td>
                                <td width="15%">{dic['msg']}</td>
                                <td width="10%"><a href="../img/{dic['screenshot']}">{dic['screenshot']}</a></td>
                            </tr>\n
                            '''
        content = content.replace('$test-result',temp)

        # 【写入文件】
        # 把每次的测试报告都保留下来
        reporter_name = 'reporter' + str(time.strftime("%Y%m%d%X").replace(':', '')) + '.html'  # 名字不要太长，否则无法生成成功

        with open(rf'{REPORTER_PATH}/{reporter_name}', mode='w', encoding='utf8') as f:
            f.write(content)

        # 在img目录下也存一个报告方便我们在发送邮件给上级领导的时候一起发送截图
        with open(rf'{IMG_PATH}/{reporter_name}', mode='w', encoding='utf8') as f:
            f.write(content)
        self.reportername += reporter_name

    # 写入数据库  =>每运行一条用例就把对应数据插入
    def write_db(self,version,module,testtype,caseid,title,result,timer,msg,img_name):
        sql = f"""
                    insert into reporter (
                        `version`,
                        `module`,
                        `testtype`,
                        `caseid`,
                        `casetitle`,
                        `result`,
                        `crt`,
                        `times`,
                        `msg`,
                        `screenshot`
                    )
                    values
                        (
                            '{version}',
                            '{module}',
                            '{testtype}',
                            '{caseid}',
                            '{title}',
                            '{result}',
                            NOW(),
                            '{timer}',
                            '{msg}',
                            '{img_name}'
                        );
                """
        self.db.change_data(sql)

    # 清理表：没运行一次都会产生一个html报告，数据库里面的数据相当于转存到html文件，所以数据库里面的数据没必要保留
    def clear_db(self):
        sql = 'truncate reporter'
        self.db.change_data(sql)




if __name__ == '__main__':
    rp = Reporter()
    rp.generate_reporter()
    # rp.clear_db()



