# -*- coding: utf-8 -*-

from odoo import fields, models, api


class ProductMaker(models.Model):
    _name = 'product.maker'
    _description = 'Product maker'

    name = fields.Char(
        string='Name',
        required=True
    )
    address = fields.Char(
        string='Address',
        required=False
    )
    product_templates_ids = fields.One2many(
        'product.template',
        'maker_id',
        'Products'
    )
    products_count = fields.Integer(
        'Products count',
        compute="_compute_products_count"
    )

    _sql_constraints = [
        (
            'name_uniq', 'unique(name)',
            u'Name must be unique !'
        )
    ]

    @api.depends('product_templates_ids')
    def _compute_products_count(self):
        for maker in self:
            maker.products_count = len(maker.product_templates_ids)
