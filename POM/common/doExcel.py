"""
【需求】
1.封装excel操作
    1、传入文件名 =》 得到excel文件对象；
    2、传入sheet名或者sheet名的下标  =》 sheet对象  =》返回sheet页对象
2.要把excel文件的绝对路径优化   =》绝对路径
    1、声明一个模块，动态获取整个框架里面每一层的绝对路径
    2、导包调用
    3、拼接
"""
import xlrd


# 操作(写、读)excel文件
class DoExcel():
    def __init__(self,file):
        self.excel = xlrd.open_workbook(file)

    # 获取excel
    def get_sheet(self,sheet_name=None,sheet_index=None):
        if sheet_name:   # 如果sheet_name不为空
            self.sheet = self.excel.sheet_by_name(sheet_name)
        elif sheet_index:
            self.sheet = self.excel.sheet_by_index(sheet_index)
        else:
            raise Exception('arguments is error!')
        return self.sheet

    # 写入excel


if __name__ == '__main__':
    # de = DoExcel('../data/wdor.xlsx')
    # de.get_sheet(sheet_name='login01')


    # excel操作
    # 1、导包
    import xlrd
    # 2、打开文件，得到excel对象
    excel = xlrd.open_workbook('../data/wdor.xlsx')
    # 3、通过excel对象获取sheet对象
    sheet = excel.sheet_by_name('login01')
    # 4、通过sheet对象读取数据 => 一行就是一条测试数据
    rows = sheet.nrows  # 返回sheet页里面有数据的行数
    for row in range(1,rows):
        li = sheet.row_values(row)
        print(*li)