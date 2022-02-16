"""
由于本项目很多地方需要用到数据库的增删改查，所以我们定义一个类，在我们的subUI和Ui类里面都可以导入然后再使用，非常方便！
"""
from POM.common.doConf import DoConf
from POM.common.PATH import *
class Dodatabase():#定义类
    # 获取url
    file_path = os.path.join(CONF_PATH, 'idoctest.ini')
    dc = DoConf(file_path)
    db_name = dc.get_value('projectBD', 'db_name')
    db_host = dc.get_value('projectBD', 'host')
    db_port = int(dc.get_value('projectBD', 'port'))
    db_user = dc.get_value('projectBD', 'user')
    db_pwd = dc.get_value('projectBD', 'pwd')
    print(db_name)
    print(db_host)
    print(db_port)
    print(db_user)
    print(db_pwd)

    # 定义一个构造方法，把我们的数据库连接和游标创建都写在里面，使用默认值传参，方便我们以后参数改变的时候直接就可以用新的参数实例化调用
    def __init__(self,database=db_name,host=db_host,port=db_port,user=db_user,password=db_pwd,autocommit=True,charset='utf8'):
        import pymysql  # 导包
        self.conn = pymysql.connect(database=database,host=host,port=port,user=user,password=password,autocommit=autocommit,charset=charset)#实例属性
        self.cur = self.conn.cursor(pymysql.cursors.SSDictCursor)#创建游标，在我们这个项目，游标返回的值最好是以字典的形式，所以我们创建的时候直接定义

    def change_data(self,string):#创建一个实例方法，里面直接是对数据库执行增删改查！写一个参数string，方便我们判断sql语句是增删改查里面的哪一个
        sql = string   # 普通变量
        if 'insert' in string:#如果是插入操作那我们就只执行sql语句，由于上面都设置了自动提交，所以不需要再提交了
            self.cur.execute(sql)#执行sql语句
        elif 'update' in string:#如果是插入操作那我们就只执行sql语句，由于上面都设置了自动提交，所以不需要再提交了
            self.cur.execute(sql)#执行sql语句
        elif 'delete' in string:#如果是插入操作那我们就只执行sql语句，由于上面都设置了自动提交，所以不需要再提交了
            self.cur.execute(sql)#执行sql语句
        elif 'select' in string:#如果是查询操作那我们就执行sql语句
            self.cur.execute(sql)#执行sql语句
            rest = self.cur.fetchall()#查到多少条信息，返回多少条，注意是以字典嵌套列表的形式返回的
            return rest#返回我们查询的信息，以便于我们进行后续操作
        elif 'truncate' in string:
            self.cur.execute(sql)  # 执行sql语句
    def __del__(self):#创建构析方法，将我们的连接关闭和游标关闭放到里面去
        self.cur.close()
        self.conn.close()
if __name__ == '__main__':
    # rest = Dodatabase().change_data(f"select customer.customerid,"
    #                           f"customerphone,"
    #                           f"customername,"
    #                           f"childsex,"
    #                           f"cast(childdate as char),"
    #                           f"creditkids,"
    #                           f"creditcloth,"
    #                           f"credittotal,"
    #                           f"cast(if(sum(totalprice) is null,'0',sum(totalprice)) as SIGNED),"  # 将查询结果强转为int型
    #                           f"count(sellsumid) "
    #                           f"from customer left join sellsum on customer.customerid = sellsum.customerid "
    #                           f"where customerphone like '{18}%' group by customer.customerid limit {30 * (1 - 1)},30;")  # 查询结果是元组
    #
    # # print('rest>>',rest)
    # db_li = []
    # key_li1 = ['customerid', 'customerphone', 'customername', 'childsex', 'cast(childdate as char)', 'creditkids',
    #            'creditcloth',
    #            'credittotal', "cast(if(sum(totalprice) is null,'0',sum(totalprice)) as SIGNED)", 'count(sellsumid)']
    # for dic in rest:
    #     temp_li = []  # 存放每条数据的value
    #     for key in key_li1:  # 通过循环遍历key_li把dict里面想要的key的value追加到temp_li里面
    #         temp_li.append(dic[key])
    #     db_li.append(temp_li)
    # print(db_li)
    file_path = os.path.join(CONF_PATH, 'boss.ini')
    dc = DoConf(file_path)
    db_name = dc.get_value('projectBD', 'db_name')
    db_host = dc.get_value('projectBD', 'host')
    db_nport = dc.get_value('projectBD', 'port')
    db_user = dc.get_value('projectBD', 'user')
    db_pwd = dc.get_value('projectBD', 'pwd')
    print(db_name)
    print(db_host)
    print(db_nport)
    print(db_user)
    print(db_pwd)
