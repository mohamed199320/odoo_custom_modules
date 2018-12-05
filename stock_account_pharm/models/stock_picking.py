# -*- coding: utf-8 -*-

from odoo import models, api, fields, _


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    invoice_id = fields.Many2one('account.invoice', string="Invoice")
