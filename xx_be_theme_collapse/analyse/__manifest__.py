# -*- coding: utf-8 -*-
{
    'name': "Analyse",
    'summary': """
        Laboratory analyses""",

    'author': "Osis",
    'website': "http://www.osis.dz",

    'category': 'Uncategorized',
    'version': '12.0.1',

    'depends': [
        'product_quality',
        'mrp_pharm',
    ],

    'data': [
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
	#Setting
        'views/analyse_type_views.xml',
        'views/analyse_sheet_views.xml',
	#Data Entry
        'views/analyse_document_views.xml',
        'views/analyse_analyse_views.xml',
	#Menus
        'views/menus.xml',
    ],
}
