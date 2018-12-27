from odoo import fields, api, _, models


class StockMove(models.Model):
    _inherit = 'stock.move'

    @api.onchange('location_id')
    def _onchange_products(self):
        res = {}
        quant_ids = self.env['stock.quant'].search(
            ['&', ('quantity', '>', 0), ('location_id', '=', self.location_id.id)])
        res['domain'] = {'product_id': [('id', 'in', quant_ids.mapped('product_id.id'))]}
        return res

    # todo: change the search to the stock quant checking quantity available
