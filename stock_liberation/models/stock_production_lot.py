from odoo import api, models


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    @api.multi
    def name_get(self):
        context = self.env.context
        # if context.get('liberation_pf') or context.get('liberation_mp'):
        results = []
        location_id = self.env['stock.location'].browse(context.get('location'))
        quant_object = self.env['stock.quant']
        for lot in self:
            available_qty = quant_object._get_available_quantity(
                product_id=lot.product_id,
                location_id=location_id,
                lot_id=lot,
            )
            name = '%s | %s %s' % (lot.name,
                                   '{0:,.2f}'.format(available_qty),
                                   lot.product_uom_id.name or ''
                                   )
            results.append((lot.id, name))
        return results
