from odoo import fields, api, _, models


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    type = fields.Selection(related="location_id.type",
                            string="Type")
