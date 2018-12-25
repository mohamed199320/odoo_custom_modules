# -*- coding: utf-8 -*-

{
    'name': "Warehouse Restrictions",

    'summary': """
         Warehouse and Stock Location Restriction on Users.""",

    'description': """
        This Module Restricts the User from Accessing Warehouse and Process Stock Moves other than allowed to Warehouses and Stock Locations.
    """,

    'author': "Osis",
    'website': "",

    'category': 'Warehouse',
    'version': '0.12',

    'depends': ['base', 'stock'],

    'data': [
        'security/security.xml',
        'views/users_view.xml',

    ],
}
