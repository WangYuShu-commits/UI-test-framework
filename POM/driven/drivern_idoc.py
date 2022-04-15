# 此处的导包是为了避免代码使用Jenkins执行的时候未能识别自定义包，需要把我们的代码加入环境变量中去
import sys

sys.path.append(r'E:\pythoncode')  # 把Python代码的工程的路径添加到 系统环境变量里面
PYTHONPATH = r'E:\pythoncode\POM'  # 把自定义包的路径声明进来

from POM.common.doExcel import DoExcel

# from GUI.POM.case.add_case import Addcase
from POM.case.idoc.idoc_login_case import IdocLoginCase

from POM.common.PATH import *

import sys, time

from POM.common.reporter01 import Reporter

"""
【类反射】 => 四个方法
hasattr(obj,name):判断对象obj里面是否存在name属性、方法、函数；存在返回True否则返回Flase；
getattr(obj,name):获取对象obj里面name属性、方法、函数；返回的内存地址
setattr(obj,name,value):向对象obj里面name属性添加value值
delattr(obj,name):删除对象obj里面的name属性、方法、函数
    obj：对象（类、模块）
    name：字符串（模块名、类名、方法名、函数名、类属性、实例属性、普通变量）
"""


class Driven():

    def __init__(self):
        file = os.path.join(DATA_PATH, 'idoc2 .xlsx')

        self.do_excel = DoExcel(file)

        self.re = Reporter()

    def driver(self, sheetname):
        sheet = self.do_excel.get_sheet(sheetname)
        rows = sheet.nrows
        for row in range(1, rows):
            temp_li = sheet.row_values(row)  # 通过行号以列表形式返回该行的数据
            li = []
            for temp in temp_li[-2].split('\n'):
                li.append(temp.split(':', 1)[1])  # 测试步骤&实际结果的数据
            # 用例编号
            li.insert(0, temp_li[0])
            # 浏览器
            li.insert(1, temp_li[4])
            # 预期结果
            li.append(temp_li[-1])
            # LoginCase.login_case(*li)
            """"
            为了解决这么多分支判断，采用类反射
            temp_li[1]模块名
            temp_li[2]类名
            temp_li[3]方法名
            思路：
                1、导入case层之下的模块的这一层 =》动态导包
                2、根据模块对象利用类反射getattr()得到类对象
                3、根据 类对象(类方法)/实例对象(实例方法)得到方法名
                4、通过方法名()
            """

            # 1、导入case层之下的模块的这一层 =》动态导包
            __import__('POM.case.idoc.' + temp_li[1])  # 动态导入excel temp_li[1]里面的模块
            module = sys.modules['POM.case.idoc.' + temp_li[1]]  # 把动态导入的模块加载到内存里面
            # 2、根据模块对象利用类反射getattr()得到类对象
            if hasattr(module, temp_li[2]):   # 判断模块module里面是否存在类temp_li[2]
                obj = getattr(module, temp_li[2])
                # 3、根据类对象(类方法) / 实例对象(实例方法)得到方法名
                if hasattr(obj, temp_li[3]):  # 判断类temp_li[2]里面是否存在方法temp_li[3]
                    func = getattr(obj, temp_li[3])
                    # 4、通过方法名()
                    start_time = time.time()
                    rest, msg, img = func(*li)
                    end_time = time.time()
                    run_time = round((end_time - start_time), 3)  # 精确到毫秒级别；插入数据库timer
                    caseid, version, module, testtype, title = temp_li[0], temp_li[5], temp_li[6], temp_li[7], temp_li[
                        8]
                    # 把每条用例的运行结果插入数据库
                    self.re.write_db(version, module, testtype, caseid, title, rest, run_time, msg, img)
                else:
                    raise Exception(f"在{temp_li[2]}类里面不存在{temp_li[3]}类方法")
            else:
                raise Exception(f"在{temp_li[1]}模块里面不存在{temp_li[2]}类")

    def idoc_login_driver(self):
        sheet = self.do_excel.get_sheet('add_cm01')
        rows = sheet.nrows
        for row in range(1, rows):
            li = sheet.row_values(row)  # 通过行号以列表形式返回该行的数据
            IdocLoginCase.idoc_login_case(*li)


if __name__ == '__main__':
    driven = Driven()
    driven.driver('idoc_login')
    # driven.driver('login')
    # driven.driver('regis')
    # driven.driver('movieCL')
    # driven.driver('boss_employee_query_case')
