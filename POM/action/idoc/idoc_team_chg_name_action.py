from POM.common.uiOperator import UiOprator

# 封装新增项目集所有的元素对象
class IdocChgNameAction():
    uo = UiOprator

    # 进入页面后的更新弹窗关闭按钮
    @classmethod
    def get_x(cls):  # 需要driver对象做后续操作，driver对象从common中的uiOperate模块中的get_driver
        return cls.uo.get_element('xpath', '//i[@class="dsm-c-icon idoc_iconfont icon-_demo_close"]')

    @classmethod
    def get_team