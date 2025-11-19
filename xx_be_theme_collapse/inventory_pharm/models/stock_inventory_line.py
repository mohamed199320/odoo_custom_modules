# -*- coding:utf-8 -*-

from odoo import models, fields, api


class InventoryLine(models.Model):
    _inherit = "stock.inventory.line"

    lot_life_date = fields.Datetime(
        'Lot life date',
        readonly=True,
        related='prod_lot_id.life_date'
    )
