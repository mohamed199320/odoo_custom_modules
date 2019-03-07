from odoo import api, models


class ProductProduct(models.Model):
    _inherit = 'product.product'

    @api.multi
    def name_get(self):
        context = self.env.context
        results = []
        product_names = super(ProductProduct, self).name_get()
        if context.get('searched_location'):
            location_id = self.env['stock.location'].browse(context.get('searched_location'))
            quant_object = self.env['stock.quant']
            for product_name in product_names:
                product = self.env['product.product'].browse(product_name[0])
                available_qty = quant_object._get_available_quantity(
                    product_id=product,
                    location_id=location_id,
                )
                name = '%s | %s %s' % (
                    product_name[1],
                    '{0:,.2f}'.format(available_qty),
                    product.uom_id.name or ''
                )
                results.append((product.id, name))
            return results
        return product_names
