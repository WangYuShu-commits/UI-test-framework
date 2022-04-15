from POM.common.uiOperator import UiOprator
# 封装登录页面所有的元素对象
class IdocNewAppAction():
    uo = UiOprator

    # 进入页面后的更新弹窗关闭按钮
    @classmethod
    def get_x(cls):  # 需要driver对象做后续操作，driver对象从common中的uiOperate模块中的get_driver
        return cls.uo.get_element('xpath', '//i[@class="dsm-c-icon idoc_iconfont icon-_demo_close"]')

    # 定位新建项目按钮
    @classmethod
    def get_create_button(cls):
        return cls.uo.get_element('id', 'create-app')

    # 定位项目属性下拉框
    @classmethod
    def get_property_select(cls):
        return cls.uo.get_element('css selector', '.select-title')

    # 定位私有选项
    @classmethod
    def get_personal_choice(cls):
        return cls.uo.get_element('xpath', '/html/body/div[2]/div/div[2]/div/div[1]/div/div[2]/div/div/ul/li[1]/span/span')

    # 定位团队选项
    @classmethod
    def get_team_choice(cls):
        return cls.uo.get_element('xpath', '/html/body/div[2]/div/div[2]/div/div[1]/div/div[2]/div/div/ul/li[2]/span/span')

    # 定位项目名称输入框
    @classmethod
    def get_name_insert(cls):
        return cls.uo.get_element('tag name', 'input')

    # 定位原型稿选项
    @classmethod
    def get_prototype(cls):
        return cls.uo.get_element('xpath', '/html/body/div[2]/div/div[2]/div/div[1]/div/div[3]/div[1]/div[2]/div[1]')

    # 定位设计稿选项
    @classmethod
    def get_design(cls):
        return cls.uo.get_element('xpath', '/html/body/div[2]/div/div[2]/div/div[1]/div/div[3]/div[1]/div[2]/div[2]')

    # 定位确定按钮
    @classmethod
    def get_sure(cls):
        return cls.uo.get_element('css selector', '.dsm-c-buttons.dsm-c-spc-button')

    # 定位取消按钮
    @classmethod
    def get_cancel(cls):
        return cls.uo.get_element('css selector', '.dsm-c-buttons')

    # 定位项目内返回按钮
    @classmethod
    def get_back(cls):
        return cls.uo.get_element('xpath', '//*[@id="app"]/div/div/div[2]/div[1]/div[1]')

    # 定位项目删除按钮
    @classmethod
    def get_del_app_button(cls):
        return cls.uo.get_element('xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[3]/ul/li[7]/span')

    # 项目删除确定按钮
    @classmethod
    def get_del_sure_button(cls):
        return cls.uo.get_element('xpath', '/html/body/div[2]/div/div[2]/div/div[2]/button[1]')

    # 点击回收站按钮
    @classmethod
    def get_truncate(cls):
        return cls.uo.get_element('xpath', '//*[@id="app"]/div/div/div[1]/div/div[1]/div[2]/div/div[1]/div[1]/ul/li[5]')

    # 定位到整个回收站表单
    @classmethod
    def get_table(cls):
        return cls.uo.get_element('css selector', '.c-table-tbody')

    # 定位到回收列表最后一个项目
    @classmethod
    def get_last_app(cls):
        return cls.uo.get_element('xpath', '//*[@id="app"]/div/div/div[1]/div/div[2]/div/div[1]/div/div[2]/div[2]/div/div/div[1]/div[2]/div[1]/table/tbody/tr[last()]/td[2]/div/div/span')

    # RP拆分提示组件
    @classmethod
    def get_first_next(cls):
        return cls.uo.get_element('xpath', '//*[@id="article-content"]/div[1]/div[3]/div[2]/div/div[1]/div/div[2]/button')

    @classmethod
    def get_second_next(cls):
        return cls.uo.get_element("xpath", '//*[@id="article-content"]/div[1]/div[3]/div[2]/div/div[1]/div/div[2]/button[2]')

    @classmethod
    def get_thred_next(cls):
        return cls.uo.get_element('xpath', '//*[@id="article-content"]/div[1]/div[3]/div[2]/div/div[1]/div/div[2]/button[2]')