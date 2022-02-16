from POM.common.uiOperator import UiOprator

# 封装登录页面所有的元素对象

class IdocLoginAction():
    uo = UiOprator

    @classmethod
    def get_username(cls):  # 需要driver对象做后续操作，driver对象从common中的uiOperate模块中的get_driver
        return cls.uo.get_element('id', 'email')

    @classmethod
    def get_password(cls):
        return cls.uo.get_element('id', 'password')

    @classmethod
    def get_login_button(cls):
        return cls.uo.get_element('id', 'login')


