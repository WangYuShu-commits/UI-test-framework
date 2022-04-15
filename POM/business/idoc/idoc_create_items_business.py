import time
from POM.common.uiOperator import UiOprator
from POM.action.idoc.idoc_create_items_action import IdocCreateItemsAction
from POM.business.idoc.idoc_login_business import IdocLoginBusiness
from pykeyboard import PyKeyboard
import re

class IdocCreateItemsBusiness():
    icia = IdocCreateItemsAction
    lb = IdocLoginBusiness
    uo = UiOprator
    @classmethod
    def idoc_create_items_business(cls, flag):  # 标签用来判断操作
        cls.lb.idoc_login_business('961537757@qq.com', 'liumengdong')  # 先登录
        cls.icia.get_x().click()   # 把新功能提示弹窗关闭
        # 创建项目集
        if flag == '新建':
            cls.icia.get_new_items().click()
            time.sleep(2)
            cls.icia.get_items_name().send_keys('测试项目集-确认新建')
            cls.icia.get_sure_button().click()
            time.sleep(2)
            cls.icia.get_first_items().click()  # 进入项目集
        # 取消创建
        elif flag == '取消新建':
            cls.icia.get_new_items().click()
            cls.icia.get_items_name().send_keys('测试项目集-取消创建')
            cls.icia.get_cancle_button().click()
            time.sleep(1)
        # 创建项目集再创建子项目集
        elif flag == '创建子项目集':
            cls.icia.get_new_items().click()
            cls.icia.get_items_name().send_keys('测试创建子项目集-确认新建')
            cls.icia.get_sure_button().click()
            time.sleep(2)
            cls.icia.get_first_items().click()  # 进入项目集
            cls.icia.get_new_items().click()
            time.sleep(1)
            cls.icia.get_items_name().send_keys('测试项目集-创建子项目集')
            cls.icia.get_sure_button().click()
        elif flag == '创建子项目':
            cls.icia.get_new_items().click()
            cls.icia.get_items_name().send_keys('测试创建项目集子项目-确认新建')
            cls.icia.get_sure_button().click()
            time.sleep(1)
            cls.icia.get_first_items().click()  # 进入项目集
            cls.icia.get_create_button().click()
            cls.icia.get_name_insert().send_keys('项目集内新建的子项目')
            cls.icia.get_design_choice().click()
            time.sleep(1)
            cls.icia.get_sure().click()
            cls.icia.get_back().click()  # 返回项目管理页面
            cls.icia.get_first_items().click()  # 进入项目集
        elif flag == '测试删除含有项目的项目集':
            cls.icia.get_new_items().click()
            cls.icia.get_items_name().send_keys('测试创建项目集子项目-确认新建')
            cls.icia.get_sure_button().click()
            time.sleep(1)
            cls.icia.get_first_items().click()  # 进入项目集
            cls.icia.get_create_button().click()
            cls.icia.get_name_insert().send_keys('项目集内新建的子项目')
            cls.icia.get_design_choice().click()
            time.sleep(1)
            cls.icia.get_sure().click()
            cls.icia.get_back().click()  # 返回项目管理页面
            time.sleep(1)
            # 只有鼠标移动过去hover才会出现设置按钮
            cls.uo.hover_ele('xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[2]/div[2]/div[1]/div/div[1]')
            cls.icia.get_set_button().click()
            cls.icia.get_del_button().click()  # 删除
            cls.icia.get_del_sure_button().click()





