import time

from POM.action.idoc.idoc_regis_action import IdocRegisAction

class IdocRegisBusiness():
    ra = IdocRegisAction  # 不是实例化，为了方便使用

    @classmethod
    def idoc_regis_business(cls, eml, pwd, copwd, jobchoice):
        # 点击注册按钮
        cls.ra.get_regis_button().click()

        # 注册邮箱输入框操作
        cls.ra.get_email().clear()
        cls.ra.get_email().send_keys(eml)

        # 注册密码输入框操作
        cls.ra.get_password().clear()
        cls.ra.get_password().send_keys(pwd)

        # 注册密码重复输入操作
        cls.ra.get_cof_password().clear()
        cls.ra.get_cof_password().send_keys(copwd)

        # 点击注册职业下拉列表
        cls.ra.get_job().click()

        # 选择一个随机选中的职业
        cls.ra.get_job_tag(jobchoice).click()

        # 点击注册
        cls.ra.get_limit_regis_button().click()
        time.sleep(1)




