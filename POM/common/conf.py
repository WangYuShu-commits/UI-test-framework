from GUI.POM.common.doConf import DoConf
from GUI.POM.common.PATH import *
file_path = os.path.join(CONF_PATH,'ticket.ini')
dc = DoConf(file_path)
url = dc.get_value('project','url')