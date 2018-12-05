# -*- coding: utf-8 -*-

from odoo import fields, models


class ProductCategoryType(models.Model):
    _name = 'product.category.type'
    _description = 'Product category type'

    name = fields.Char(
        string='Name',
        required=True
    )

    description = fields.Char(
        string='Description',
    )

    sequence_id = fields.Many2one(
        'ir.sequence',
        string="Sequence"
    )

    _sql_constraints = [
        ('name_uniq', 'unique(name)', 'Name must be unique !'
         )
    ]
