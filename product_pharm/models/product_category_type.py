# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class ProductCategoryType(models.Model):
    _name = 'product.category.type'
    _description = 'Product category type'

    name = fields.Char(
        string='Name',
        required=True
    )

    _sql_constraints = [
        ('name_uniq', 'unique(name)', 'Name must be unique !'
         )
    ]
