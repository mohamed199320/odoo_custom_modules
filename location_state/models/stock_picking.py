from odoo import fields, models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    op_type = fields.Selection(related="location_id.type",
                               store=True,
                               string="Operation")
