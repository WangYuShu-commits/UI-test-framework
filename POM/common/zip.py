import sys
import time

sys.path.append(r'D:\pythoncode')  # 把Python代码的工程的路径添加到 系统环境变量里面
PYTHONPATH = r'D:\pythoncode\GUI自动化'  # 把自定义包的路径声明进来
from POM.common.PATH import *
import os
import zipfile
"""
1.参数file表示文件的路径或类文件对象(file-like object);
2.参数mode指示打开zip文件的模式，默认值为'r'，表示读已经存在的zip文件，也可以为'w'或'a'，w'表示新建一个zip文档或覆盖一个已经存在的zip文档，'a'表示将数据附加到一个现存的zip文档中;
3.参数compression表示在写zip文档时使用的压缩方法，它的值可以是zipfile. ZIP_STORED 或zipfile. ZIP_DEFLATED。如果要操作的zip文件大小超过2G，应该将allowZip64设置为True
"""
def zipDir(dirpath,outFullName):
    """
    压缩指定文件夹
    :param dirpath: 目标文件夹路径
    :param outFullName: 压缩文件保存路径+xxxx.zip
    """
    # 先判断我们的目标目录是否存在img.zip，如果有则先删除
    if os.path.exists(os.path.join(COMMON_PATH,'img.zip')):
        os.remove(os.path.join(COMMON_PATH,'img.zip'))

    zip = zipfile.ZipFile(outFullName,"w",zipfile.ZIP_DEFLATED)  # 获取zip对象

    """
    parent：起始路径。
    dirnames：起始路径下的文件夹。
    filenames：第三个是起始路径下的文件。
    函数从给定的rootdir进行遍历，此时parent=rootdir
    """

    for path,dirnames,filenames in os.walk(dirpath):
        # os.walk输入一个路径名称，以yield的方式(其实是一个生成器)返回一个三元组 dirpath, dirnames, filenames
        # 去掉目标跟路径，只对目标文件夹下边的文件及文件夹进行压缩
        fpath = path.replace(dirpath,'')
        for filename in filenames:
            print('ziping %s' % filename)
            zip.write(os.path.join(path,filename),os.path.join(fpath,filename))
    zip.close()

def argument():
    content = input('Input target foler and zip Name,like: "a b"\n')
    tar,des = content.split()
    return tar,des

if __name__ == '__main__':

    zipDir(r'D:\pythoncode\GUI\POM\img','img.zip')
    time.sleep(10)