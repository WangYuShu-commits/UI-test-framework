from configparser import ConfigParser

class DoConf():
    def __init__(self,file_path):
        self.cf = ConfigParser()  # 实例化对象
        self.cf.read(file_path, encoding='utf8')  # 读取配置文件信息
    # 获取所有节点
    def get_sections(self):
        return self.cf.sections()
    # 获取某个节点下所有的选项
    def get_options(self,section):
        return self.cf.options(section)
    def get_value(self,section,option):
        return self.cf.get(section,option)

if __name__ == '__main__':
    pass
    # cf = ConfigParser()   # 实例化对象
    # content = cf.read(r'../conf/ticket.ini',encoding='utf8')    # 读取配置文件信息
    # print(content)
    # options = cf.options('projectBD')     # 获取某个节点下的所有选项
    # print(options)
    # sections = cf.sections()     # 获取所有节点
    # print(sections)
    # host_value = cf.get('projectBD','host')
    # print(host_value)