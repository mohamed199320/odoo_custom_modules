# -*- coding: utf-8 -*-
{
    'name': "Control quality",

    'summary': """
        Control quality
         """,

    'author': "Osis",
    'website': "http://www.osis.com",
    'category': 'Uncategorized',
    'version': '0.1',

    'depends': [
        'product_quality',

    ],

    'data': [
        'security/ir.model.access.csv',
        'data/control_point_sequence.xml',
        'data/location_data.xml',
        'report/control_quality_report.xml',
        'views/control_point_views.xml',
        'views/control_quality_views.xml',
        'views/configuration_view.xml',
        'views/menus.xml',

    ],

}
