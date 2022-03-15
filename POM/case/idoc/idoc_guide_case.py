import time

from POM.business.idoc.idoc_guide_business import IdocGuideBusiness
from POM.common.uiOperator import UiOprator
class IdocLoginCase():
    igb = IdocGuideBusiness
    uo = UiOprator

    @classmethod
    def idoc_login_case(cls, caseid, browser, tag, how, what, expt):
        # 在每条GUI测试用例调用之前都必须得到driver对象，所以必须首先调用get_driver方法
        cls.uo.get_driver(browser)

        # 调用业务逻辑层的业务
        cls.igb.idoc_guide_business(tag)
        # 断言
        rest, msg, img = cls.uo.assert_equal(caseid, how, what, expt)
        # 数据清理；关闭浏览器
        cls.uo.close_browser()
        return rest, msg, img


if __name__ == '__main__':
    # 列表版本（数据类型版本）的数据驱动 =》 把测试数据放在py文件里面  放在外面的实现方法 =》放在excel里面
    IdocLoginCase.idoc_login_case('guide_case_001', 'Chrome', '正向流程', 'css selector', '.name', '全部')
    IdocLoginCase.idoc_login_case('guide_case_001', 'Chrome', '输入图钉后跳过', 'css selector', '.name', '全部')
    IdocLoginCase.idoc_login_case('guide_case_001', 'Chrome', '返回上一步', 'css selector', '.title', '添加设计')
