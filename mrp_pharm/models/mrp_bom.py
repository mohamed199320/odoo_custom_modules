# -*- coding:utf-8 -*-

from odoo import models, fields
from odoo.addons import decimal_precision as dp


class BOM(models.Model):
    _inherit = "mrp.bom"

    transfer_type_id = fields.Many2one(
        'stock.picking.type',
        'Picking Type',
        default=lambda self: self.env.ref('mrp_pharm.production_picking_type')
    )
    amm = fields.Float(
        string='A.M.M', digits=dp.get_precision('Product Price'))
