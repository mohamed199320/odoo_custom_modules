from odoo import fields, api, _, models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    operation_type = fields.Selection(related="location_id.type",
                                      store=True,
                                      string="Operation")
