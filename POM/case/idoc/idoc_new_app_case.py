import time

from POM.business.idoc.idoc_new_app_businesss import IdocNewAppBusiness
from POM.common.uiOperator import UiOprator
class IdocNewAppCase():
    inab = IdocNewAppBusiness
    uo = UiOprator

    @classmethod
    def idoc_new_app_case(cls, caseid, browser, flag, how, what, expt):
        # 在每条GUI测试用例调用之前都必须得到driver对象，所以必须首先调用get_driver方法
        cls.uo.get_driver(browser)

        # 调用业务逻辑层的业务
        cls.inab.idoc_new_app_business(flag)
        # 断言
        rest, msg, img = cls.uo.assert_equal(caseid, how, what, expt)
        # 数据清理；关闭浏览器
        cls.uo.close_browser()

        return rest, msg, img


if __name__ == '__main__':
    # IdocNewAppCase().idoc_new_app_case('new_app_case001', 'Chrome', '创建私有原型稿', 'xpath', '/html/body/div/div/div/div[2]/div[2]/a[2]/div', '原型稿')
    # IdocNewAppCase().idoc_new_app_case('new_app_case001', 'Chrome', '创建私有设计稿', 'xpath', '/html/body/div/div/div/div[2]/div[1]/div[3]/div[1]/div/span', '私有')
    # IdocNewAppCase().idoc_new_app_case('new_app_case001', 'Chrome', '创建团队设计稿', 'xpath', '//*[@id="app"]/div/div/div[2]/div[2]/a[3]/div', '设计稿')
    # IdocNewAppCase().idoc_new_app_case('new_app_case001', 'Chrome', '创建团队原型稿', 'xpath', '/html/body/div/div/div/div[2]/div[1]/div[3]/div[1]/div/span', '团队')
    IdocNewAppCase().idoc_new_app_case('new_app_case001', 'Chrome', '创建一个项目并删除', 'xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[2]/div/div/div[1]/div[2]/div[1]/table/tbody/tr[1]/td[2]/div/div/span', 'ceshiceshi')