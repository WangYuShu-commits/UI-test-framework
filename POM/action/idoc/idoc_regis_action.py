import time

from POM.common.uiOperator import UiOprator

# 封装登录页面所有的元素对象

class IdocRegisAction():
    uo = UiOprator

    @classmethod
    def get_regis_button(cls):  # 需要driver对象做后续操作，driver对象从common中的uiOperate模块中的get_driver
        return cls.uo.get_element('link text', '立即注册')

    @classmethod
    def get_email(cls):
        return cls.uo.get_element('id', 'email')

    @classmethod
    def get_password(cls):
        return cls.uo.get_element('id', 'password')

    @classmethod
    def get_cof_password(cls):
        return cls.uo.get_element('id', 'cofPassword')

    @classmethod
    def get_job(cls):
        return cls.uo.get_element('id', 'job')


    @classmethod
    def get_job_tag(cls, jobchoice):
        # 随机获取下拉框里的职业并选择
        if jobchoice == '产品经理':
            return cls.uo.get_element('xpath', '/html/body/section/div/div[2]/div/div[4]/div/ul/li[1]')
        if jobchoice == '项目经理':
            return cls.uo.get_element('xpath', '/html/body/section/div/div[2]/div/div[4]/div/ul/li[2]')
        if jobchoice == '设计师':
            return cls.uo.get_element('xpath', '/html/body/section/div/div[2]/div/div[4]/div/ul/li[3]')
        if jobchoice == '开发工程师':
            return cls.uo.get_element('xpath', '/html/body/section/div/div[2]/div/div[4]/div/ul/li[4]')
        if jobchoice == '运营人员':
            return cls.uo.get_element('xpath', '/html/body/section/div/div[2]/div/div[4]/div/ul/li[5]')
        if jobchoice == '其他':
            return cls.uo.get_element('xpath', '/html/body/section/div/div[2]/div/div[4]/div/ul/li[6]')

    @classmethod
    def get_limit_regis_button(cls):
        return cls.uo.get_element('id', 'register')