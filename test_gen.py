# -*- coding: utf-8 -*-
from docx import Document
doc = Document()
doc.add_paragraph('测试中文_智慧商品信息管理系统')
doc.save(r'D:\deepseek\deepseek\dessert-management\test.docx')
print('OK')
