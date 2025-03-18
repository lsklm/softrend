from PySide2 import QtCore
from PySide2 import QtGui
from PySide2 import QtWidgets
import shiboken2
import pymxs
rt = pymxs.runtime
from functools import partial
import random
import fnmatch
from datetime import datetime
import re
import os

#~ cloth_mats = set(['K2401', 'K2402', 'K2403', 'K2404', 'K2405'])
leg_mats = set(['Black', 'LegWood', 'Chrome'])
cameras = set(['front', 'side', 'back'])
prod_fam_count = {}
active_model = {}
active_fam = ""
wildcard_override = ""
noRender = False
wildcard_override_reverse = False

clothMaterials = {}
clothMaterials['Adamson'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Newman'] = set(['Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Bob'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Naomi'] = set(['Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Bond'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Meta'] = set(['Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Mac']    = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kalahari901', 'Kalahari106', 'Kalahari604', 'Kalahari201', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['MacNew'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Abbott'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Brunei5', 'Brunei29', 'Brunei33', 'Brunei40', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Linja'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Brunei5', 'Brunei29', 'Brunei33', 'Brunei40', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Laguuna'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Bait'] = set(['Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Brunei5', 'Brunei29', 'Brunei33', 'Brunei40', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Don'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Linova2', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Hugo'] = set(['Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Benny'] = set(['Bellagio13', 'Bellagio14', 'Bellagio324', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Brunei5', 'Brunei29', 'Brunei33', 'Brunei40', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Groovy'] = set(['Avelina9884', 'Avelina9852', 'Avelina9516', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Simon'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Brunei5', 'Brunei29', 'Brunei33', 'Brunei40', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Karl'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Brunei5', 'Brunei29', 'Brunei33', 'Brunei40', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Emma'] = set(['Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Brunei5', 'Brunei29', 'Brunei33', 'Brunei40', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['MiaKlassik'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['MiaModern'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['MiaFunkis'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['MiaCompact'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Opera'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Brunei5', 'Brunei29', 'Brunei33', 'Brunei40', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Fuuga'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kalahari901', 'Kalahari106', 'Kalahari604', 'Kalahari201', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Cello'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Youtoo91', 'Youtoo977', 'Youtoo154', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Junior'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kalahari901', 'Kalahari106', 'Kalahari604', 'Kalahari201', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Brunei5', 'Brunei29', 'Brunei33', 'Brunei40', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['MingChair'] = set(['Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio62', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Viola'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'Spirit12', 'Spirit59', 'Spirit213', 'Spirit250', 'Spirit516', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Volt'] = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Intro'] = set(['Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])
clothMaterials['Harles'] = set(['Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181'])



legMaterials = {}
legMaterials['Adamson'] = {'Black': 'C5010-0011', 'Oak': 'A0801-0129'}
legMaterials['Newman'] = {'Black': 'A0801-0024', 'Oak': 'A0801-0135', 'Chrome': 'A0802-0001'}
legMaterials['Bob'] = {'Black': 'A0801-0024', 'Oak': 'A0801-0135'}
legMaterials['Naomi'] = {'Black': 'A0801-0024', 'Oak': 'A0801-0135', 'Chrome': 'A0802-0001'}
legMaterials['Bond'] = {'Black': 'A0801-0024', 'Oak': 'A0801-0135'}
legMaterials['Meta'] = {'Oak': {'S01-S2': 'A0803-0024', 'S01-S3': 'A0803-0025', 'S01-F1': 'A0803-0026', 'S01-2DL2CR': 'A0803-0028', 'S01-S15': 'A0803-0028'}}
legMaterials['Mac'] = {}
legMaterials['MacNew'] = {'Black': 'A0801-0024', 'Oak': 'A0801-0135'}
legMaterials['Abbott'] = {'Black': 'C5010-0005', 'Oak': {'default': 'A0801-0097', 'S03-F': 'C5010-0004'}}
legMaterials['Linja'] = {'Black': 'A0802-0023', 'Oak': 'A0801-0101'}
legMaterials['Laguuna'] = {'Oak': 'A0801-0037', 'Wenge': 'A0801-0038'}
legMaterials['Bait'] = {'Black': 'A0802-0034'}
legMaterials['Don'] = {}
legMaterials['Hugo'] = {'Oak': 'A0801-0029', 'Wenge': 'A0801-0030'}
legMaterials['Benny'] = {'Oak': 'A0801-0019', 'Wenge': 'A0801-0020', 'Whitened': 'A0801-0021'}
legMaterials['Groovy'] = {'Chrome': 'A0802-0002'}
legMaterials['Simon'] = {'Oak': 'A0801-0037', 'Wenge': 'A0801-0038'}
legMaterials['Karl'] = {'Oak': 'A0801-0043', 'Wenge': 'A0801-0045'}
legMaterials['Emma'] = {'Oak': 'A0801-0029', 'Wenge': 'A0801-0030'}
legMaterials['MiaKlassik'] = {'Oak': 'A0801-0003', 'Wenge': 'A0801-0004'}
legMaterials['MiaModern'] = {'Oak': 'A0801-0003', 'Wenge': 'A0801-0004'}
legMaterials['MiaFunkis'] = {'Oak': 'A0801-0003', 'Wenge': 'A0801-0004'}
legMaterials['MiaCompact'] = {'Oak': 'A0801-0007', 'Wenge': 'A0801-0008'}
legMaterials['Opera'] = {'Oak': 'A0801-0057', 'Wenge': 'A0801-0058'}
legMaterials['Fuuga'] = {'Oak': 'A0801-0097', 'Wenge': 'A0801-0099'}
legMaterials['Cello'] = {'Black': 'A0802-0022'}
legMaterials['Junior'] = {'Oak': 'A0801-0050', 'Wenge': 'A0801-0051'}
legMaterials['MingChair'] = {'Oak': 'A0801-0134'}
legMaterials['Viola'] = {'Oak': {'S63-M200': 'C5010-0052', 'S63-M180': 'C5010-0049', 'S63-M160': 'C5010-0046', 'S63-M140': 'C5010-0043', 'S63-M120': 'C5010-0040'}, 'Wenge': {'S63-M200': 'C5010-0053', 'S63-M180': 'C5010-0050', 'S63-M160': 'C5010-0047', 'S63-M140': 'C5010-0044', 'S63-M120': 'C5010-0041'}}
legMaterials['Volt'] = {'Black': 'A0801-0024', 'Oak': 'A0801-0135'}
legMaterials['Intro'] = {'Oak': 'C5010-0055'} # Partial..
legMaterials['Harles'] = {'Black': 'black', 'Oak': 'oak'} # Incorrect code

allMaterials = set()
for matFam in clothMaterials:
    allMaterials |= clothMaterials[matFam]

currentlyAvailableMats = set(['Bergen', 'Linova', 'Avelina', 'Bellagio', 'Spirit', 'Kalahari', 'Brunei', 'Youtoo', 'Kentash', 'Mystic', 'Black', 'Chrome', 'Oak', 'Whitened', 'Wenge', 'MiltonNew', 'Titan', 'Unique'])

# OVERRIDES
# allMaterials = set(['EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'Bellagio13', 'Bellagio14', 'Bellagio324', 'Bellagio355', 'Bellagio451', 'Bellagio68', 'Bellagio245', 'Kentash134', 'Kentash312', 'Kentash403', 'Kentash405', 'Kentash509', 'Linova100', 'Linova2', 'Linova12', 'Linova213', 'Mystic112', 'Mystic250', 'Mystic311', 'Mystic324', 'Mystic395', 'Mystic503', 'Mystic514', 'Mystic602', 'MiltonNew03', 'MiltonNew04', 'MiltonNew11', 'MiltonNew17', 'MiltonNew19', 'MiltonNew14', 'MiltonNew18', 'MiltonNew23', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181', 'Oak', 'Black']) # Affects only Cloth Preview renders
allMaterials = set(['Avelina9884', 'Avelina9852', 'Avelina9516', 'Avelina9132', 'Avelina9930', 'Avelina9491', 'Avelina9220', 'Avelina9180', 'Avelina9573', 'EnjoyMe8', 'EnjoyMe19', 'EnjoyMe22', 'Bergen104', 'Bergen303', 'Bergen803', 'Bergen900', 'Titan29', 'Titan407', 'Titan45', 'Titan51', 'Titan336', 'Titan347', 'Unique11', 'Unique44', 'Unique124', 'Unique140', 'Unique181', 'Black', 'Oak']) # Affects only Cloth Preview renders
currentlyAvailableMats = set(['Titan', 'Oak', 'Chrome', 'Wenge']) # Limit materials to mat family
# clothMaterials['MacNew'] = set(['MiltonNew14']) # Affects only body
# wildcard_override = "15CL1DSR" # To render specific product. Use model nr without family nr.
# wildcard_override_reverse = True # Reverse wildcard override and skip this model.
# cameras = set(['front'])

# Fix errors  copy from linux terminal
# renderFix="MacNew/S401-F_MiltonNew14_side"

if 'renderFix' in locals():
    renderFixParams = renderFix.split('/')
    renderFixParams2 = renderFixParams[1].split('_')
    renderFixParams3 = renderFixParams2[0].split('-')

    fix_product=renderFixParams[0]
    wildcard_override = renderFixParams3[1]
    cameras = set([renderFixParams2[2]])
    clothMaterials[fix_product] = set([renderFixParams2[1]])

# print(fix_product)
# print(wildcard_override)
# print(cameras)
# print(clothMaterials[fix_product])


all_fams = set(['Adamson', 'Abbott', 'Don', 'Newman', 'Mac', 'MacNew', 'Porto', 'Meta', 'Naomi', 'Laguuna', 'Linja', 'Bob', 'Volt', 'Fuuga', 'Opera', 'Cello', 'Viola', 'Junior'])

# noRender = True # Enable this line to disable sending jobs to Backburner

if noRender:
    print("No jobs will be sent to Backburner")

def get_prod_set():
    # Count all layers
    layerCount = rt.layerManager.count
    prod_set = set()
    prod_fam_list = []
    global prod_fam_count

    # Get all layers
    for x in range (0, layerCount):
        layer = rt.layerManager.getLayer(x)
        if layer.name != "0":
            prod_fam = layer.name.split('_')[0]
            prod_set.add(prod_fam)
            prod_fam_list.append(prod_fam)
            
    prod_set = list(prod_set)
    prod_set.sort()
    set(prod_set)
    
    for prod_fam in prod_set:
        prod_fam_count[prod_fam] = prod_fam_list.count(prod_fam)
        active_model[prod_fam] = 0
    
    #~ print prod_fam_count
    return prod_set

def manageXrefs(fam): # Enable/Disable xrefs
    xref_count = rt.objXRefMgr.recordCount
    fam = fam.lower()

    for i in range(1, xref_count+1):
        xref_name = rt.objXRefMgr.GetRecord(i).srcFileName
        xref_name = xref_name.lower()
        
        if fam in xref_name:
            if fam != "AA-Cloth":
                rt.objXRefMgr.GetRecord(i).enabled = True
                print("XRef enabled: " + xref_name)
        else:
            rt.objXRefMgr.GetRecord(i).enabled = False
            # print "XRef disabled: " + xref_name

def show_prod_fam(fam):
    global prod_fam_count
    global active_model
    global active_fam
    
    if active_fam == fam:
        if active_model[fam] < prod_fam_count[fam]:
            active_model[fam] += 1
        else:
            active_model[fam] = 0
    else:
        active_fam = fam
        active_model[fam] = 0
        manageXrefs(fam)
    
    layerCount = rt.layerManager.count
    i = 1 # Counter for selected Product Family layers
    for x in range (0, layerCount):
        layer = rt.layerManager.getLayer(x)

        wildcard = fam + "*"
        if fnmatch.fnmatch(layer.name, wildcard):
            if active_model[fam] == 0: # Show all
                layer.on = True
                # Unhide all objects in layer
                root = rt.rootScene[rt.Name('world')].object
                for node in root.children:
                    if str(rt.superClassOf(node)) == "GeometryClass":
                        if fam.lower() in node.name.lower():
                            node.isHidden = False
            else:
                if i == active_model[fam]: # Show one model
                    layer.on = True
                else:
                    layer.on = False
            i+=1
        else:
            if layer.name != "0": # Don't touch default layer
                layer.on = False

        if fam == "AA-Cloth":
            camera=rt.getNodeByName("clothCam")
            if camera:
                rt.viewport.setcamera(camera)
        else:
            camera=rt.getNodeByName("side")
            if camera:
                rt.viewport.setcamera(camera)

    rt.redrawViews()
    
    num_layers = i-1
    num_materials = len(clothMaterials[fam])
    num_legs = len(legMaterials[fam])
    total = (num_layers * num_materials + num_layers * num_legs) * 3
    print(fam + " | Models: " + str(num_layers) + " | Materials: " + str(num_materials) + " | Legs: " + str(num_legs) + " | TOTAL: " + str(total))
    return

def render_all_prod_fam(part="body"):
    for fam in get_prod_set():
        if fam == "AA-Cloth":
            print("Skip Cloth fam")
        else:
            render_prod_fam(fam, part)
            print(fam)

def render_prod_fam(fam, part="all"):
    print("Rendering " + fam)
    layerCount = rt.layerManager.count
    
    if noRender != True:
        m = rt.netrender.getmanager()
        m.connect('manual', '2013WS')
    
    manageXrefs(fam)
    
    nr = 1

    # Switch between Body and Leg materials if parts rendered separately
    if part == "body":
        materials = clothMaterials[fam]
    elif part == "legs":
        materials = legMaterials[fam]
    elif part == "clothPreview":
        materials = allMaterials
    else:
        materials = clothMaterials[fam]
    
    materials = list(materials)
    materials.sort()
    set(materials)
    
    for mat in materials:
        if rt.scenematerials[mat]:
            if mat in allMaterials:

                allNodes = rt.rootScene[rt.Name('world')].object.Children
                
                for node in allNodes:
                    node_name = node.name
                    if fam.lower() in node_name.lower():
                        node.isHidden = False # Unhide all objects on layer
                        
                        if "cloth" in node_name:
                            if part != "legs":
                                rt.getNodeByName(node.Name).material = rt.scenematerials[mat]
                            else:
                                node.isHidden = True # Hide cloth objects for Legs only render
                        elif "leg" in node_name:
                            if part != "body":
                                if mat == "Black":
                                    if "Metal" not in node_name:
                                        if "Cap" not in node_name:
                                            if "Paint" not in node_name:
                                                node.isHidden = True
                                elif mat == "Chrome":
                                    if "Metal" not in node_name:
                                        if "Cap" not in node_name:
                                            node.isHidden = True
                                else:
                                    if "Wood" not in node_name:
                                        node.isHidden = True
                                        
                                if "Cap" not in node_name:
                                    rt.getNodeByName(node.Name).material = rt.scenematerials[mat] ### Might rewrite with for loop as there could be multiple nodes with the same name.
                                else:
                                    rt.getNodeByName(node.Name).material = rt.scenematerials["LegCaps"]
                            else:
                                node.isHidden = True # Hide leg objects for Cloth only render
                        elif "zipper" in node_name:
                            if part == "body":
                                rt.getNodeByName(node.Name).material = rt.scenematerials["Zipper"]
                            else:
                                node.isHidden = True # Hide zipper objects for Legs only render
                        elif "mattress" in node_name:
                            if part == "body":
                                if "Bottom" in node_name:
                                    rt.getNodeByName(node.Name).material = rt.scenematerials["MattressBottom"]
                                elif "Top" in node_name:
                                    rt.getNodeByName(node.Name).material = rt.scenematerials["MattressTop"]
                                elif "Zipper" in node_name:
                                    rt.getNodeByName(node.Name).material = rt.scenematerials["MattressZipper"]
                            else:
                                node.isHidden = True # Hide mattress objects for Legs only render
                        elif "floor" in node_name:
                            if part == "body":
                                rt.getNodeByName(node.Name).material = rt.scenematerials["BedFloor"]
                            else:
                                node.isHidden = True # Hide floor objects for Legs only render
                        elif "sides" in node_name:
                            if part == "body":
                                rt.getNodeByName(node.Name).material = rt.scenematerials["BedSides"]
                            else:
                                node.isHidden = True # Hide floor objects for Legs only render
                        elif "metal" in node_name:
                            if part == "body":
                                rt.getNodeByName(node.Name).material = rt.scenematerials["Chrome"]
                            else:
                                node.isHidden = True # Hide floor objects for Legs only render
                        elif "system" in node_name:
                            if part == "body":
                                if "Wood" in node_name:
                                    rt.getNodeByName(node.Name).material = rt.scenematerials["Oak"]
                                elif "Black" in node_name:
                                    rt.getNodeByName(node.Name).material = rt.scenematerials["Black"]
                                elif "Gray" in node_name:
                                    rt.getNodeByName(node.Name).material = rt.scenematerials["Gray"]
                                elif "Metal" in node_name:
                                    rt.getNodeByName(node.Name).material = rt.scenematerials["Chrome"]
                            else:
                                node.isHidden = True # Hide floor objects for Legs only render

                for x in range (0, layerCount):
                    for y in range (0, layerCount):
                        hide_layer = rt.layerManager.getLayer(y)
                        if hide_layer.on == True:
                            hide_layer.on = False
                    
                    layer = rt.layerManager.getLayer(x)
                    wildcard = fam + "*"
                    layer_in_fam = fnmatch.fnmatch(layer.name, wildcard)
                    
                    if wildcard_override == "":
                            render_product = True
                    else:
                        model = layer.name.split('-')[-1]
                        if model == wildcard_override:
                            render_product = not wildcard_override_reverse
                        else:
                            render_product = wildcard_override_reverse
            
                    if layer_in_fam and render_product:
                        layer.on = True
                        rt.redrawViews()

                        matFam =  re.sub(r'\d+', '', mat)
                        
                        if matFam in currentlyAvailableMats:
                            print(str(nr) + " " + layer.name + " " + mat)
                            
                            if part == "clothPreview":
                                renderCameras = set(["clothCam"])
                            else:
                                renderCameras = cameras
                            
                            for cam in renderCameras:
                                camera=rt.getNodeByName(cam)
                                if camera:
                                    rt.viewport.setcamera(camera)
                                
                                subfolder = ""
                                
                                # Put FULL renders into separate subfolder
                                if part == "all":
                                    subfolder = "full_render\\"
                                
                                # Add correct product code
                                if part == "clothPreview":
                                    prod_code = "" # Disable prod_code for cloth preview renders
                                    
                                elif part == "legs":
                                    prod_code = layer.name.split('_')[1]
                                    legMat = legMaterials[fam][mat]
                                    if isinstance(legMat, dict):
                                        if prod_code in legMat:
                                            leg_code = legMat[prod_code]
                                        else:
                                            leg_code = legMat['default']
                                    else:
                                        leg_code = legMat
                                        
                                else:
                                    prod_code = layer.name.split('_')[1]

                                if "open" in layer.name:
                                    prod_code = prod_code + "_" + layer.name.split('_')[2]
                                    
                                    
                                output_path = "Z:\\Softrend\\render\\output\\"+ fam + "\\" + subfolder
                                
                                if not os.path.exists(output_path):
                                    os.makedirs(output_path)
                                    print("Created folder: " + output_path)
                                
                                if part == "clothPreview":
                                    output_path += mat + "_.png"
                                
                                elif part == "legs":
                                    output_path += prod_code + "_legs_" + leg_code + "_" + cam + "_.png"
                                    
                                else:
                                    output_path += prod_code + "_" + mat + "_" + cam + "_.png"
                                    
                                print(output_path)
                                
                                rt.redrawViews()
                                
                                if noRender != True:
                                    if m.netStatus is None:
                                        m.connect('manual', 'K2013WS')
                                    job = m.newjob()
                                    job.fromFrame = 0
                                    job.toFrame = 0
                                    job.frameOutputName = output_path
                                    job.name = layer.name + " " + mat + " " + cam + " " + str(random.randrange(10000, 99999))
                                    job.submit()
                                
                            nr+=1
                        else:
                            print("-- SKIPPED " + mat + " (override currentlyAvailableMats)")
            else:
                print("-- SKIPPED : " + mat + " (override allMaterials)")
        else:
            print("--- ERROR: Material " + mat + " not found") 
            
    show_prod_fam(fam)
    camera=rt.getNodeByName("side")
    if camera:
        rt.viewport.setcamera(camera)
    rt.redrawViews()
    return

# If renderFix is passed, start render on launch
if 'renderFix' in locals():
    print("RENDERFIX initiated: " + renderFix)
    render_prod_fam(fix_product, "body")


class PyMaxDockWidget(QtWidgets.QDockWidget):
    def __init__(self, parent=None):
        super(PyMaxDockWidget, self).__init__(parent)
        self.setWindowFlags(QtCore.Qt.Tool)
        self.setWindowTitle('Softrend Renderer Manager v2.0')
        self.initUI()
        self.setAttribute(QtCore.Qt.WA_DeleteOnClose)
        
    def initUI(self):
        main_layout = QtWidgets.QGridLayout()
        label = QtWidgets.QLabel("PRODUCT")
        main_layout.addWidget(label, 0, 0)
        label.setAlignment(QtCore.Qt.AlignCenter | QtCore.Qt.AlignBottom)
        
        label = QtWidgets.QLabel("ALL")
        main_layout.addWidget(label, 0, 1)
        label.setAlignment(QtCore.Qt.AlignCenter | QtCore.Qt.AlignBottom)
        
        label = QtWidgets.QLabel("Body only")
        main_layout.addWidget(label, 0, 2)
        label.setAlignment(QtCore.Qt.AlignCenter | QtCore.Qt.AlignBottom)
        
        label = QtWidgets.QLabel("Legs only")
        main_layout.addWidget(label, 0, 3)
        label.setAlignment(QtCore.Qt.AlignCenter | QtCore.Qt.AlignBottom)
        
        layers = get_prod_set()
        
        x=1
        y=0
        
        for fam in layers:
            button_prod = QtWidgets.QPushButton(fam)
            button_prod.clicked.connect(partial(show_prod_fam, fam))
            main_layout.addWidget(button_prod, x, y)
            y+=1
            
            if fam == "AA-Cloth":
                button_render = QtWidgets.QPushButton("Render")
                button_render.clicked.connect(partial(render_prod_fam, fam, "clothPreview"))
                main_layout.addWidget(button_render, x, y)
            else:
                button_render = QtWidgets.QPushButton("Render")
                button_render.clicked.connect(partial(render_prod_fam, fam))
                main_layout.addWidget(button_render, x, y)
                y+=1
                
                button_render2 = QtWidgets.QPushButton("Body")
                button_render2.clicked.connect(partial(render_prod_fam, fam, "body"))
                main_layout.addWidget(button_render2, x, y)
                y+=1
                
                button_render3 = QtWidgets.QPushButton("Legs")
                button_render3.clicked.connect(partial(render_prod_fam, fam, "legs"))
                main_layout.addWidget(button_render3, x, y)
            y=0
            x+=1
        
        button_render2 = QtWidgets.QPushButton("ALL")
        button_render2.clicked.connect(partial(render_all_prod_fam, "body"))
        main_layout.addWidget(button_render2, x, 2)

        widget = QtWidgets.QWidget()
        widget.setLayout(main_layout)
        self.setWidget(widget)
        self.resize(250, 100)
        

def main():
    # Cast the main window HWND to a QMainWindow for docking
    # First, get the QWidget corresponding to the Max windows HWND:
    main_window_qwdgt = QtWidgets.QWidget.find(rt.windows.getMAXHWND())
    # Then cast it as a QMainWindow for docking purposes:
    main_window = shiboken2.wrapInstance(shiboken2.getCppPointer(main_window_qwdgt)[0], QtWidgets.QMainWindow)
    w = PyMaxDockWidget(parent=main_window)
    w.setFloating(True)
    w.show()

if __name__ == '__main__':
    main()