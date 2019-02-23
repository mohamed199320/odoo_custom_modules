from odoo import api, models


class ProductProduct(models.Model):
    _inherit = 'product.product'

    @api.multi
    def name_get(self):
        context = self.env.context
        results = []
        if context.get('searched_location'):
            location_id = self.env['stock.location'].browse(context.get('searched_location'))
            quant_object = self.env['stock.quant']
            for product in self:
                available_qty = quant_object._get_available_quantity(
                    product_id=product,
                    location_id=location_id,
                )
                name = '%s | %s %s' % (
                    product.display_name,
                    '{0:,.2f}'.format(available_qty),
                    product.uom_id.name or ''
                )
                results.append((product.id, name))
            return results
        return super(ProductProduct, self).name_get()
