# -*- coding:utf-8 -*-

from odoo import models, fields


class ProductCategory(models.Model):
    _inherit = 'product.category'

    production_picking_type_id = fields.Many2one(
        'stock.picking.type',
        'Production operation',
        domain=[('code', '=', 'mrp_operation')]
    )
