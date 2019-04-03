# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class ProductDci(models.Model):
    _name = 'product.dci'
    _description = 'DCI'

    name = fields.Char(
        'Name', required=True
    )

    product_templates_ids = fields.One2many(
        'product.template',
        'dci',
        'Products'
    )
    products_count = fields.Integer(
        'Products count',
        compute="_compute_products_count"
    )
    _sql_constraints = [
        ('name_uniq', 'unique(name)', u'Name must be unique !')
    ]

    @api.depends('product_templates_ids')
    def _compute_products_count(self):
        for dci in self:
            dci.products_count = len(dci.product_templates_ids)
