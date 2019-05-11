# -*- coding:utf-8 -*-

from odoo import models, fields, api


class SalesPrevisionLine(models.Model):
    _inherit = "sale.prevision.line"

    initial_qty = fields.Integer(
        'Initial Quantity',
        default=0
    )
