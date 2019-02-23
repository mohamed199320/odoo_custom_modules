from odoo import fields, api, _, models


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    lot_life_date = fields.Datetime(
        'Life date',
        related="lot_id.life_date",
        readonly=True
    )
