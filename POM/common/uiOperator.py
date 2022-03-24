import time
from selenium import webdriver
from POM.common.doConf import DoConf
from POM.common.PATH import *
import cv2 as cv
import os
from PIL import ImageGrab
from selenium.common.exceptions import ElementNotVisibleException
from selenium.webdriver.common.action_chains import ActionChains



# 采用类方法
class UiOprator():
    # 获取url
    file_path = os.path.join(CONF_PATH,'idoctest.ini')
    dc = DoConf(file_path)
    url = dc.get_value('project','url')
    @classmethod
    def get_driver(cls,browser,wait_time=2):
        '''
        传入浏览器类型获取对应的driver对象
        :param browser:  str 浏览器类型
        :param wait_time:  int 隐式等待时间
        :return: none
        '''
        if browser == 'firefox' or browser == 'FireFox':
            cls.driver = webdriver.Firefox()
        elif browser == 'chrome' or browser == 'Chrome':
            cls.driver = webdriver.Chrome()
        elif browser == 'edge' or browser == 'Edge':
            cls.driver = webdriver.Edge()
        else:
            raise Exception("browser is not exits")
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(wait_time)
        cls.driver.get(cls.url)
    @classmethod
    def switch_handle(cls):
        '''
        切换页柄
        :return: none
        '''
        handle = cls.driver.current_window_handle  # 获取当前光标所处的句柄
        li = cls.driver.window_handles   # 获取driver对象打开的窗口的所有句柄，以列表返回
        cls.driver.switch_to.window(li[-1])  # 切换到当driver对象打开窗口的最新的句柄
    @classmethod
    def hover_ele(cls, how1, what1):
        '''
        该方法需传入一个坐标，鼠标hover该坐标
        :return: none
        '''
        tiget = cls.driver.find_element(how1, what1)
        ActionChains(cls.driver).move_to_element(tiget).perform()
    @classmethod
    def get_iframe(cls, iframe_path):
        '''
        为了切换进入iframe框架内方便定位元素
        :param iframe_path: iframe在html中的位置
        :return: none
        '''

        iframe = cls.driver.find_element('xpath', f'{iframe_path}')
        cls.driver.switch_to.frame(iframe)
    @classmethod
    def scroll_last(cls, x, y):
        '''
        该方法可以让滚动条滚动到指定的位置，用于定位超出列表长度的元素
        x:x轴的值
        y：y轴需要滚动的值
        :return: none
        '''
        cls.driver.execute_script(f"window.scrollBy({x}.{y})")
    # @classmethod
    # def mouse_thing(cls, x, y, botton):  # 鼠标单击操作
    #     '''
    #     该函数用作进行全局鼠标操作
    #     :param x: x轴的值
    #     :param y: y轴的值
    #     :param botton: 1：左键  2：右键  3：鼠标中键
    #     :return: 无
    #     '''
    #     mouse = PyMouseMeta()
    #     mouse.click(x, y, button=botton)
    @classmethod
    def mouse_right_click(cls, how2, what2):
        '''
        用于鼠标右击元素
        :param how2: 定位元素的方式
        :param what2: 定位元素的表达式
        :return: none
        '''
        tiget1 = cls.driver.find_element(how2, what2)
        ActionChains(cls.driver).context_click(tiget1).perform()
    @classmethod
    def get_element(cls,how,what,wait_time=1,per_time=1):
        '''
        自己封装的显式等待
        :param how: str 使用什么方式定位元素
        :param what: str 定位什么元素
        :param wait_time: 总共等待时间
        :param per_time: 每隔多少时间去查找
        :return:
        '''
        # return cls.driver.find_element(how,what)
        timer = 0
        error_msg = ''
        while True:
            if timer > wait_time:
                raise Exception(f'元素查找超时，异常信息为：\n{error_msg}')
            try:
                if cls.driver.find_element(how,what).is_displayed() or cls.driver.find_element(how,what).is_enabled():
                    return cls.driver.find_element(how,what)
                else:
                    raise ElementNotVisibleException
            except Exception as e:
                error_msg = e
                timer += per_time
                time.sleep(1)
                continue
    @classmethod
    def javascript_send(cls, whitch, ele, word):
        '''
        针对无法使用sendkeys输入的文本框，使用js输入
        :param word: 需要输入的文本
        :param ele: 需要输入的输入框元素
        :return: none
        '''
        cls.driver.execute_script(f'document.getElementsBy{whitch}("{ele}")[0].value="{word}"')
    @classmethod
    def get_element_by_opcv(cls,how,what):
        """
        使用opencv定位元素的坐标
        :param how: 使用什么方式传入值
        :param what: 需要匹配的图片的名字
        :return:
        """
        imagdir = OPCV_PATH  # 定义图像的默认目录
        ImageGrab.grab().save(imagdir + 'screen.png')  # 保存屏幕截图
        source = cv.imread(imagdir + 'screen.jpg')  # 打开截图的图片
        template = cv.imread(imagdir + what)  # 打开模板图片

        # 调用opencv自带的matchTemplate方法进行模板匹配（截图图片，匹配的模板图片，匹配的算法）
        result = cv.matchTemplate(source, template, cv.TM_CCOEFF_NORMED)

        pos_start = cv.minMaxLoc(result)[3]  # 获取匹配成功后的起始坐标
        simiarity = cv.minMaxLoc(result)[1]  # 获取匹配近似度
        x = int(pos_start[0]) + int(template.shape[1] / 2)  # 计算匹配对象的中心坐标X和Y
        y = int(pos_start[1]) + int(template.shape[0] / 2)
        # 根据匹配度返回坐标，如果小于85%，则匹配失败返回无效坐标（-1，-1）
        if simiarity < 0.90:
            return (-1, -1)
        else:

            return (x, y)

    # 定义一个类用于JS注入
    @classmethod
    def get_execute_script(cls,datatime):
        return cls.driver.execute_script(f"document.getElementById('childdate').value='{datatime}'")

    @classmethod
    def close_browser(cls):
        cls.driver.quit()
    @classmethod
    def markup_element(cls,how,what):
        element = cls.get_element(how,what) # 找到元素
        cls.driver.execute_script('arguments[0].style.border="5px solid red"',element) # 通过JavaScript在元素上添加border样式

    # 断言
    # 元素文本内容恒等
    @classmethod
    def assert_equal(cls, caseid, how, what, expt):
        # 实际结果
        try:
            rest = cls.get_element(how, what).text  #获取文本内容
        except Exception as e:
            print(f'【{caseid}】测试失败，请检查您的用例，或者代码')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '错误', e, img_name

        if rest == expt:
            print(f'【{caseid}】测试通过')
            cls.markup_element(how,what)
            time.sleep(0.5)
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '成功','无',img_name  # result,msg,img_name
        else:
            print(f'【{caseid}】测试失败')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '失败','无',img_name

    # 元素文本内容包含
    @classmethod
    def assert_contains(cls,caseid,how,what,expt):
        # 实际结果
        try:
            rest = cls.get_element(how, what).text  # 获取文本内容
        except Exception as e:
            print(f'【{caseid}】测试失败，请检查您的用例，或者代码')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下

            return '错误', e, img_name
        if expt in rest:
            print(f'【{caseid}】测试通过')
            cls.markup_element(how, what)
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '成功','无',img_name#result,msg,img_name
        else:
            print(f'【{caseid}】测试失败')
            img_name = time.strftime("%Y%m%d%X").replace(':','') + '.png' # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH,img_name)
            img_name_path2 = os.path.join(STATIC_PATH,img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)#利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)#利用driver截图并保存在img目录下
            return '失败','无',img_name

    # 元素文本内容不包含
    @classmethod
    def assert_not_contains(cls, caseid, how, what, expt):
        # 实际结果
        try:
            rest = cls.get_element(how, what).text  # 获取文本内容
        except Exception as e:
            print(f'【{caseid}】测试失败，请检查您的用例，或者代码')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下

            return '错误', e, img_name
        if expt not in rest:
            print(f'【{caseid}】测试通过')
            cls.markup_element(how, what)
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '成功', '无', img_name  # result,msg,img_name
        else:
            print(f'【{caseid}】测试失败')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '失败', '无', img_name

    # 数据库断言
    @classmethod
    def assert_db(cls,caseid,rest_db,expt):
        if len(rest_db) == int(expt):

            print(f'【{caseid}】测试通过')
            return '成功', '无', '无'  # result,msg,img_name
        else:
            print(f'【{caseid}】测试失败')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            return '失败','无',img_name
    # 页面元素没有预期结果
    @classmethod
    def assert_not_have(cls, caseid, expt):
        if expt not in cls.driver.page_source:
            print(f'【{caseid}】测试通过')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '成功', '无', img_name  # result,msg,img_name
        else:
            print(f'【{caseid}】测试失败')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '失败', '无', img_name
    @classmethod
    def assert_contain_pagesource(cls,caseid,expt):
        if expt in cls.driver.page_source:
            print(f'【{caseid}】测试通过')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '成功', '无', img_name  # result,msg,img_name
        else:
            print(f'【{caseid}】测试失败')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '失败', '无', img_name


    # 图像识别断言
    @classmethod
    def assert_opcv(cls, caseid, png_name, target_name,expt):
        '''

        :param caseid: 用例编号
        :param png_name: 模板（截图）图片名字
        :param target_name: 匹配的图片名字
        :param expt: 预期结果--相似度
        :return:
        '''
        source = cv.imread(OPCV_PATH+rf"\{png_name}")     # 打开截图的图片
        template = cv.imread(OPCV_PATH+rf"\{target_name}")    # 打开模板图片
        # 调用opencv自带的matchTemplate方法进行模板匹配（截图图片，匹配的模板图片，匹配的算法）
        result = cv.matchTemplate(source, template, cv.TM_CCOEFF_NORMED)
        # pos_start = cv.minMaxLoc(result)[3]  # 获取匹配成功后的起始坐标
        simiarity = cv.minMaxLoc(result)[1]  # 获取匹配近似度
        if simiarity > int(expt):
            print(f'【{caseid}】测试通过')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '成功', '无', img_name  # result,msg,img_name
        else:
            print(f'【{caseid}】测试失败')
            img_name = time.strftime("%Y%m%d%X").replace(':', '') + '.png'  # 生成唯一的img_name
            img_name_path = os.path.join(IMG_PATH, img_name)
            img_name_path2 = os.path.join(STATIC_PATH, img_name)
            # 利用driver对象截图,把截图保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path)  # 利用driver截图并保存在img目录下
            cls.driver.get_screenshot_as_file(img_name_path2)  # 利用driver截图并保存在img目录下
            return '失败', '无', img_name
    # 人为手动设置cookie,解决验证码问题
    @classmethod
    def set_cookie(cls,usname,pwd):
        cls.driver.add_cookie({"name":"username","value":f"{usname}"})
        cls.driver.add_cookie({"name":"password","value":f"{pwd}"})
        time.sleep(5)
        cls.driver.refresh()

