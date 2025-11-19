# -*- coding: utf-8 -*-



{
    'name': "stock_bl_v2",
    'version': '1.0',
    'depends': ['stock','report_xlsx'],
    'author': "Author Name",
    'category': 'Category',
    'description': """
    Description text
    """,
    # data files always loaded at installation
    'data': [
        # 'security/ir.model.access.csv',
        'views/stock_bl_manu_v2.xml',
        'views/stock_bl_v2_view.xml',
        'views/stock_bl_report_v2.xml',
    ],
    # data files containing optionally loaded demonstration data
    'demo': [
        'demo/demo_data.xml',
    ],
}