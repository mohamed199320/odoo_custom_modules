# -*- coding: utf-8 -*-

<<<<<<< HEAD
from odoo import models, fields
=======
from odoo import models, api, fields, _
>>>>>>> master


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    invoice_id = fields.Many2one('account.invoice', string="Invoice")
