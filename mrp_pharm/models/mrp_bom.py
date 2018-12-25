# -*- coding:utf-8 -*-

from odoo import models, fields


class BOM(models.Model):
    _inherit = "mrp.bom"

    transfer_type_id = fields.Many2one(
        'stock.picking.type',
        'Picking Type',
    )
