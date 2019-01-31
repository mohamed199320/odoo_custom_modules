from odoo import api, models


class MoveLine(models.Model):
    _inherit = 'stock.move.line'

    @api.multi
    def name_get(self):
        context = self.env.context
        if context.get('liberation_pf') or context.get('liberation_mp'):
            results = []
            quant_object = self.env['stock.quant']
            for line in self:
                available_qty = quant_object._get_available_quantity(
                    location_id=line,
                )
                name = '%s | %s %s' % (line.name,
                                       '{0:,.2f}'.format(available_qty),
                                       line.uom_id.name or ''
                                       )
                results.append((line.id, name))
            return results
        return super(ProductProduct, self).name_get()
