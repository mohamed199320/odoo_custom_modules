# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class ProductCategory(models.Model):
    _inherit = 'product.category'

    type_id = fields.Many2one(
        'product.category.type',
        string='Type',
        track_visibility='always'
    )

    produced_lot_sequence_id = fields.Many2one(
        'ir.sequence',
        string='Produced Lot sequence'
    )
