import time
from POM.common.uiOperator import UiOprator
from POM.action.idoc.idoc_new_app_action import IdocNewAppAction
from POM.business.idoc.idoc_login_business import IdocLoginBusiness
from pykeyboard import PyKeyboard

class IdocNewAppBusiness():
    inaa = IdocNewAppAction
    lb = IdocLoginBusiness
    uo = UiOprator
    @classmethod
    def idoc_new_app_business(cls, flag):  # 标签用来判断操作
        cls.lb.idoc_login_business('961537757@qq.com', 'liumengdong')  # 先登录
        cls.inaa.get_x().click()  # 把新功能提示弹窗关闭
        if flag == '创建私有原型稿':
            cls.inaa.get_create_button().click()
            time.sleep(1)
            keyboard = PyKeyboard()
            keyboard.press_key(keyboard.delete_key)  # 先删除默认值
            time.sleep(1)
            keyboard.type_string("ceshiceshi")
            time.sleep(1)
            keyboard.press_key(keyboard.enter_key)
            time.sleep(1)
            cls.inaa.get_property_select().click()
            cls.inaa.get_personal_choice().click()
            cls.inaa.get_prototype().click()
            cls.inaa.get_sure().click()

        elif flag == '创建私有设计稿':
            cls.inaa.get_create_button().click()
            keyboard = PyKeyboard()
            time.sleep(1)
            keyboard.press_key(keyboard.delete_key)  # 先删除默认值
            time.sleep(1)
            keyboard.type_string("ceshiceshi")
            time.sleep(1)
            keyboard.press_key(keyboard.enter_key)
            time.sleep(1)
            cls.inaa.get_property_select().click()
            cls.inaa.get_personal_choice().click()
            cls.inaa.get_design().click()
            cls.inaa.get_sure().click()

        elif flag == '创建团队设计稿':
            cls.inaa.get_create_button().click()
            time.sleep(1)
            keyboard = PyKeyboard()
            keyboard.press_key(keyboard.delete_key)  # 先删除默认值
            time.sleep(1)
            keyboard.type_string("ceshiceshi")
            time.sleep(1)
            keyboard.press_key(keyboard.enter_key)
            time.sleep(1)
            cls.inaa.get_property_select().click()
            cls.inaa.get_team_choice().click()
            cls.inaa.get_design().click()
            cls.inaa.get_sure().click()
        elif flag == '创建团队原型稿':
            cls.inaa.get_create_button().click()
            time.sleep(1)
            keyboard = PyKeyboard()
            keyboard.press_key(keyboard.delete_key)  # 先删除默认值
            time.sleep(1)
            keyboard.type_string("ceshiceshi")
            time.sleep(1)
            keyboard.press_key(keyboard.enter_key)
            time.sleep(1)
            cls.inaa.get_property_select().click()
            cls.inaa.get_team_choice().click()
            cls.inaa.get_prototype().click()
            cls.inaa.get_sure().click()