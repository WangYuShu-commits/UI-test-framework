from POM.business.idoc.idoc_create_items_business import IdocCreateItemsBusiness
from POM.common.uiOperator import UiOprator
class IdocCreateItemsCase():
    icib = IdocCreateItemsBusiness
    uo = UiOprator

    @classmethod
    def idoc_create_items_case(cls, caseid, browser, flag, how, what, expt):
        # 在每条GUI测试用例调用之前都必须得到driver对象，所以必须首先调用get_driver方法
        cls.uo.get_driver(browser)

        # 调用业务逻辑层的业务
        cls.icib.idoc_create_items_business(flag)
        # 断言
        rest, msg, img = cls.uo.assert_equal(caseid, how, what, expt)
        # 数据清理；关闭浏览器
        cls.uo.close_browser()
        return rest, msg, img

if __name__ == '__main__':
    # IdocCreateItemsCase.idoc_create_items_case('create_items_case_001', 'Chrome', '新建', 'xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[2]/div/div/div/div', '目前还没有任何项目')
    # IdocCreateItemsCase.idoc_create_items_case('create_items_case_001', 'Chrome', '创建子项目集', 'xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div[2]/div[1]/div/div/span', '测试项目集-创建子项目集')
    # IdocCreateItemsCase.idoc_create_items_case('create_items_case_001', 'Chrome', '创建子项目', 'xpath', '/html/body/div/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div[2]/div[1]/div/div/span', '新项目项目集内新建的子项目')
    # IdocCreateItemsCase.idoc_create_items_case('create_items_case_001', 'Chrome', '取消新建', 'xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[1]/div[1]/div[2]/span', '新建项目集')
    IdocCreateItemsCase.idoc_create_items_case('create_items_case_001', 'Chrome', '测试删除含有项目的项目集', 'tag name', 'p', '项目集内还存在项目，请移除后再试')