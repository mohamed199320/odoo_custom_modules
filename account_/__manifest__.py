# -*- coding: utf-8 -*-
{
    'name': '_Accounting_',
    'version': '0.1',
    'author': '',
    'website': '',
    'category': 'account',
    'depends': ['account', 'web_tour'],
    'data': [
        'data/account_accountant_data.xml',
        'data/digest_data.xml',
        'security/account_accountant_security.xml',
        'views/digest_views.xml',
        'views/res_config_settings_views.xml',
        'views/product_views.xml',
        'wizard/account_change_lock_date.xml',
    ],

    'installable': True,
    'auto_install': False,
    'uninstall_hook': "uninstall_hook",
}
