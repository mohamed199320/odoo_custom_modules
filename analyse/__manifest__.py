# -*- coding: utf-8 -*-
{
    'name': "Analyse",

    'summary': """
        Laboratory analyses""",

    'author': "Osis",
    'website': "http://www.osis.dz",

    'category': 'Uncategorized',
    'version': '0.1',

    'depends': [
        'product_quality',
        'mrp_pharm',
    ],

    'data': [
        'security/ir.model.access.csv',
        'views/analyse_type_views.xml',
        'views/analyse_file_views.xml',
        'views/analyse_sheet_views.xml',
        'views/analyse_views.xml',
        'views/menus.xml',
        'data/sequence_data.xml',
    ],
}
