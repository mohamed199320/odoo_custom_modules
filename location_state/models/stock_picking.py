from odoo import fields, api, _, models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    op_type = fields.Char(related="picking_type_id.name", store=True, string="Operation")
