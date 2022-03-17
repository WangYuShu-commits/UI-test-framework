import time
from POM.common.uiOperator import UiOprator
from POM.action.idoc.idoc_create_items_action import IdocCreateItemsAction
from POM.business.idoc.idoc_login_business import IdocLoginBusiness
from pykeyboard import PyKeyboard

class IdocNewAppBusiness():
    icia = IdocCreateItemsAction
    lb = IdocLoginBusiness
    uo = UiOprator
    @classmethod
    def idoc_new_app_business(cls, flag):  # 标签用来判断操作
        cls.lb.idoc_login_business('961537757@qq.com', 'liumengdong')  # 先登录
        cls.icia.get_x().click()   # 把新功能提示弹窗关闭