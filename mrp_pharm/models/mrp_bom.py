# -*- coding:utf-8 -*-

from odoo import models, fields


class BOM(models.Model):
    _inherit = "mrp.bom"

    transfer_type_id = fields.Many2one(
        'stock.picking.type',
        'Picking Type',
        default=lambda self: self.env.ref('mrp_pharm.production_picking_type')
    )

    picking_type_id = fields.Many2one(
        'stock.picking.type',
        'Picking Type',
        default=lambda self: self.env.ref('mrp_pharm.production_picking_type')
    )
