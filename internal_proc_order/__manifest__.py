# -*- coding: utf-8 -*-


{
    'name': "Demande d'appro Interne",
    'version': '11.0.0.1',
    'depends': ['purchase',
                'hr',
                'product_pharm',
                'purchase_requisition'],
    'author': 'Osis',
    'website': 'https://www.osis.dz',
    'category': '',
    'data': [

       'security/security.xml',
       'security/ir.model.access.csv',
       'views/res_partner_view.xml',
       'views/res_company_view.xml',
       'views/internal_proc_view.xml',
       'views/purchase_view.xml',
       'views/proc_report.xml',
       'views/report_tco.xml',
       'views/report_appro.xml',
       'data/internal_order_sequence.xml',
       'data/activity_type.xml',
    ],
    'auto_install': False,
    'installable': True,
    'application': False,
}

