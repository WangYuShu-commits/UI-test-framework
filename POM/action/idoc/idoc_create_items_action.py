from POM.common.uiOperator import UiOprator

# 封装新增项目集所有的元素对象
class IdocCreateItemsAction():
    uo = UiOprator

    # 进入页面后的更新弹窗关闭按钮
    @classmethod
    def get_x(cls):  # 需要driver对象做后续操作，driver对象从common中的uiOperate模块中的get_driver
        return cls.uo.get_element('xpath', '//i[@class="dsm-c-icon idoc_iconfont icon-_demo_close"]')

    # 封装创建项目集按钮
    @classmethod
    def get_new_items(cls):
        return cls.uo.get_element('css selector', '.header-item-btn')

    # 封装项目集名字输入框
    @classmethod
    def get_items_name(cls):
        return cls.uo.get_element('xpath', '/html/body/div[2]/div/div[2]/div/div[2]/div/div/input')

    # 封装确定按钮
    @classmethod
    def get_sure_button(cls):
        return cls.uo.get_element('css selector', '.dsm-c-buttons.dsm-c-spc-button')

    # 封装取消按钮
    @classmethod
    def get_cancle_button(cls):
        return cls.uo.get_element('css selector', '.dsm-c-buttons')