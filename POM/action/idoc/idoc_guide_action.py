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

    # 定位继续按钮
    @classmethod
    def get_go_on_button(cls):
        return cls.uo.get_element('xpath', '//button[@class="dsm-c-button"]')

    # 定位返回上一步按钮
    @classmethod
    def get_back_button(cls):
        return cls.uo.get_element('xpath', '//div[@class="last-step-btn"]')

    # 定位跳过按钮
    @classmethod
    def get_skip_button(cls):
        return cls.uo.get_element('xpath', '//button[@class="c-guide-jump-button"]')

    # 定位图钉评论输入区域
    @classmethod
    def get_comment_area(cls):
        return cls.uo.get_element('class', '.dsm-c-textarea2')

    # 弹窗里的跳过
    @classmethod
    def get_skip_inner_button(cls):
        return cls.uo.get_element('class', '.dsm-c-buttons')