import time
from POM.common.uiOperator import UiOprator
from POM.action.idoc.idoc_guide_action import IdocGuideAction
from POM.business.idoc.idoc_login_business import IdocLoginBusiness
from pykeyboard import PyKeyboard

class IdocGuideBusiness():
    ga = IdocGuideAction  # 不是实例化，为了方便使用
    lb = IdocLoginBusiness
    uo = UiOprator

    @classmethod
    def idoc_guide_business(cls, tag):  # 标签用来判断操作
        cls.lb.idoc_login_business('961537757@qq.com', 'liumengdong')   # 先登录
        cls.ga.get_x().click()   # 把新功能提示弹窗关闭
        if tag == "正向流程":
            cls.ga.get_head().click()  # 点击头像
            cls.ga.get_guide_button().click()  # 点击新手引导
            time.sleep(2)
            cls.uo.switch_handle()  # 切换句柄
            cls.ga.get_start_button().click()  # 点击开始
            time.sleep(1)
            cls.ga.get_go_on_button().click()  # 点击继续按钮
            time.sleep(1)
            cls.ga.get_go_on_button().click()  # 点击继续按钮
            time.sleep(1)
            cls.ga.get_comment_area().click()  # 点击输入区域
            time.sleep(1)
            keyboard = PyKeyboard()
            keyboard.type_string("ceshiceshi")
            keyboard.press_key(keyboard.enter_key)
            # cls.uo.javascript_send('TagName', 'textarea', '测试测试')
            # cls.ga.get_comment_area().send_keys("测试测试测试测试")  # 输入图钉文案
            cls.ga.get_go_on_button().click()  # 点击继续按钮
            cls.ga.get_start_button().click()  # 点击开始使用--回到首页
        elif tag == "输入图钉后跳过":
            cls.ga.get_head().click()  # 点击头像
            cls.ga.get_guide_button().click()  # 点击新手引导
            time.sleep(2)
            cls.uo.switch_handle()  # 切换句柄
            cls.ga.get_start_button().click()  # 点击开始
            time.sleep(1)
            cls.ga.get_go_on_button().click()  # 点击继续按钮
            time.sleep(1)
            cls.ga.get_go_on_button().click()  # 点击继续按钮
            time.sleep(1)
            cls.ga.get_comment_area().click()  # 点击输入区域
            keyboard = PyKeyboard()
            keyboard.type_string("ceshiceshi")
            keyboard.press_key(keyboard.enter_key)
            # cls.uo.javascript_send('TagName', 'textarea', '测试测试')
            cls.ga.get_skip_button().click()   # 跳过
            cls.ga.get_skip_inner_button().click()  # 弹窗里的跳过--回到首页
        elif tag == "返回上一步":
            cls.ga.get_head().click()  # 点击头像
            cls.ga.get_guide_button().click()  # 点击新手引导
            time.sleep(2)
            cls.uo.switch_handle()  # 切换句柄
            cls.ga.get_start_button().click()  # 点击开始
            time.sleep(1)
            cls.ga.get_go_on_button().click()  # 点击继续按钮
            time.sleep(1)
            cls.ga.get_back_button().click()  # 点击返回--回到添加设计的页面class=title=添加设计