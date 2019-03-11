# -*- coding: utf-8 -*-
{
    'name': "Control quality",

    'summary': """
        Control quality
         """,

    'author': "Osis",
    'website': "http://www.osis.com",
    'category': 'Quality',
    'version': '0.1',

    'depends': [
        'stock_liberation',
    ],

    'data': [
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'data/location_data.xml',
        'views/control_quality_views.xml',
        'views/stock_quant_views.xml',
        'views/res_config_settings_views.xml',
        'views/control_point_views.xml',
        'views/stock_picking_views.xml',
        'views/menus.xml',
        'report/control_quality_report.xml',

    ],

}
