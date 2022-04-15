import re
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
        elif flag == "创建一个项目并删除":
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
            time.sleep(3)
            cls.inaa.get_first_next().click()
            time.sleep(1)
            cls.inaa.get_second_next().click()
            time.sleep(1)
            cls.inaa.get_thred_next().click()
            time.sleep(1)
            cls.inaa.get_back().click()
            # 鼠标最近查看的项目
            time.sleep(2)
            cls.uo.mouse_right_click('xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[1]/div[2]/div/div[1]/div[1]/div[2]/div')
            time.sleep(1)
            cls.inaa.get_del_app_button().click()
            cls.inaa.get_del_sure_button().click()
            cls.inaa.get_truncate().click()
            # 如果删除的项目在回收站最下面或许点击不到，需要将滚动条滚动到最下面去
            # cls.inaa.get_last_app().location_once_scrolled_into_view
            # time.sleep(1)
            # ele = cls.inaa.get_table()    # 获取整个表单
            # li = re.findall('<tr class="c-table-tr" (.*?)>', ele.get_attribute('innerHTML'))
            # if len(li) > 13:
            #
            #     cls.uo.scroll_last(0, 50)
            # //*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[2]/div/div/div[1]/div[2]/div[3]/div  滚动条