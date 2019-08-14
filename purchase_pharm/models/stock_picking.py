# -*- coding: utf-8 -*-

from odoo import fields, models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    purchase_id = fields.Many2one(
        'purchase.order',
        related='move_lines.purchase_line_id.order_id',
        string="Purchase Orders",
        readonly=True,
        store=True
    )
