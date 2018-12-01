# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class ProductCategory(models.Model):
    _inherit = 'product.category'

    internal_lot_number = fields.Char(
        string='Internal lot number',
        store=True
    )

    @api.model
    def create(self, vals):
        vals['internal_lot_number'] = self.env['ir.sequence'].next_by_code(
            'product.category')
        return super(ProductCategory, self).create(vals)
