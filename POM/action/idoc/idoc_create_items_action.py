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
        return cls.uo.get_element('xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[1]/div[1]/div[2]/span')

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
    # 子项目集列表中的xpath
    @classmethod
    def get_items_son(cls):
        return cls.uo.get_element('xpath', '//*[@id="node_q3qoUGnjT"]/span/span/span')

    # 定位新建的项目/项目集列表第一个
    @classmethod
    def get_first_items(cls):
        return cls.uo.get_element('xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[2]/div[2]/div[1]/div/div[1]')
    # 新建项目按钮
    @classmethod
    def get_create_button(cls):
        return cls.uo.get_element('id', 'create-app')

    # 定位项目名称输入框
    @classmethod
    def get_name_insert(cls):
        return cls.uo.get_element('xpath', '/html/body/div[2]/div/div[2]/div/div[1]/div/div[1]/div/input')

    # 定位确定按钮
    @classmethod
    def get_sure(cls):
        return cls.uo.get_element('css selector', '.dsm-c-buttons.dsm-c-spc-button')

    # 定位项目内返回按钮
    @classmethod
    def get_back(cls):
        return cls.uo.get_element('css selector', '.dsm-c-icon.idoc_iconfont.icon-_preview_back')

    # 定位项目列表下拉按钮
    @classmethod
    def get_down_button(cls):
        return cls.uo.get_element('xpath', '//*[@id="node_jXmo1MWzd"]/span/i/i')

    # 定位下拉列表里的第一个项目集
    @classmethod
    def get_son_first_items(cls):
        return cls.uo.get_element('xpath', '//*[@id="node_q3qoUGnjT"]/span/span')

    # 选择设计稿
    @classmethod
    def get_design_choice(cls):
        return cls.uo.get_element('xpath', '/html/body/div[2]/div/div[2]/div/div[1]/div/div[3]/div[1]/div[2]/div[2]')

    # 点击第一个项目集的设置按钮
    @classmethod
    def get_set_button(cls):
        return cls.uo.get_element('xpath', '/html/body/div/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[2]/div[2]/div[1]/div/div[4]/div/i')

    # 点击删除按钮
    @classmethod
    def get_del_button(cls):
        return cls.uo.get_element('xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[3]/ul/li[4]/span')

    # 点击删除后的确定弹框里面的确定按钮
    @classmethod
    def get_del_sure_button(cls):
        return cls.uo.get_element('xpath', '/html/body/div[2]/div/div[2]/div/div[2]/button[1]')