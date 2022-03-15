import time

from POM.action.idoc.idoc_login_action import IdocLoginAction

class IdocLoginBusiness():
    la = IdocLoginAction  # 不是实例化，为了方便使用

    @classmethod
    def idoc_login_business(cls, user, pwd):
        # 用户名输入框操作
        cls.la.get_username().clear()
        cls.la.get_username().send_keys(user)

        # 密码输入框操作
        cls.la.get_password().clear()
        cls.la.get_password().send_keys(pwd)

        # 登录按钮输入框操作
        cls.la.get_login_button().click()
        time.sleep(5)