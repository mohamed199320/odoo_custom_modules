# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class productMaker(models.Model):
    _name = 'product.maker'
    _description = 'Product maker'

    name = fields.Char(
        string='Name',
        required=True
    )
    address = fields.Char(
        string='Address',
        required=True
    )

    _sql_constraints = [
        (
            'name_uniq', 'unique(name)',
            u'Name must be unique !'
        )
    ]
