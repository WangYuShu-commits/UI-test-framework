import time

from POM.business.idoc.idoc_regis_business import IdocRegisBusiness
from POM.common.uiOperator import UiOprator
class IdocRegisCase():
    irb = IdocRegisBusiness
    uo = UiOprator

    @classmethod
    def idoc_regis_case(cls, caseid, browser, eml, pwd, copwd, jobchoice, how, what, expt):
        if expt == '快速入门':
            eml1 = eml + str(int(time.time())) + "@qq.com"
            cls.uo.get_driver(browser)
            cls.irb.idoc_regis_business(eml1, pwd, copwd, jobchoice)
            rest, msg, img = cls.uo.assert_equal(caseid, how, what, expt)
            cls.uo.close_browser()
            return rest, msg, img
        # 在每条GUI测试用例调用之前都必须得到driver对象，所以必须首先调用get_driver方法
        cls.uo.get_driver(browser)
        # 调用业务逻辑层的登录业务
        cls.irb.idoc_regis_business(eml, pwd, copwd, jobchoice)
        # 断言
        rest, msg, img = cls.uo.assert_equal(caseid, how, what, expt)
        # 数据清理；关闭浏览器
        cls.uo.close_browser()
        return rest, msg, img


if __name__ == '__main__':
    # 列表版本（数据类型版本）的数据驱动 =》 把测试数据放在py文件里面  放在外面的实现方法 =》放在excel里面
    # IdocRegisCase.idoc_regis_case('regis_case_001', 'Chrome', '123123', '123123', '123123', '项目经理', 'css selector', '.error-message', '请输入格式正确邮箱。')
    IdocRegisCase.idoc_regis_case('regis_case_002', 'Chrome', 'ts123333@qq.com', '123123', '123123', '项目经理', 'id', 'login', '登录')
