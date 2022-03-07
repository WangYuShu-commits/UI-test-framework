from POM.common.uiOperator import UiOprator
# 封装登录页面所有的元素对象
class IdocGuideAction():
    uo = UiOprator

    # 进入页面后的更新弹窗关闭按钮
    @classmethod
    def get_x(cls):  # 需要driver对象做后续操作，driver对象从common中的uiOperate模块中的get_driver
        return cls.uo.get_element('xpath', '//i[@class="dsm-c-icon idoc_iconfont icon-_demo_close"]')

    # 定位头像
    @classmethod
    def get_head(cls):
        return cls.uo.get_element('xpath', '//div[@class="dsm-c-icon idoc_iconfont icon-_demo_close"]')

    # 定位快速入门按钮
    @classmethod
    def get_guide_button(cls):
        return cls.uo.get_element('link text', '快速入门')

    # 定位立即开始按钮
    @classmethod
    def get_start_button(cls):
        return cls.uo.get_element('class', '.dsm-c-button')
