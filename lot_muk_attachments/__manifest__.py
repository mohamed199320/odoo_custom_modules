# -*- encoding: utf-8 -*-

{
    'name': 'Lot Attachment Muk',
    'version': '1.0',
    'author': 'Osis',
    'website': 'http://osis.ca',
    'depends': ['muk_dms',
                'mrp_production_traceability'],
    'data': [
        "data/directories_data.xml",
        'security/ir.model.access.csv',
        'views/lot_view.xml'
    ],
    'installable': True,
    'auto_install': False,
    'application': False,
}
