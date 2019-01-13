# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class ProductDci(models.Model):
    _name = 'product.dci'
    _description = 'DCI'

    name = fields.Char(
        'Name', required=True
    )

    _sql_constraints = [
        ('name_uniq', 'unique(name)', u'Name must be unique !')
    ]
