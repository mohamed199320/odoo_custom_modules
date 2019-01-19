from odoo import api, models


class ProductProduct(models.Model):
    _inherit = 'product.product'

    @api.model
    def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
        location_id = self.env['stock.location'].browse(self.env.context.get('searched_location'))
        if location_id:
            results = super(ProductProduct, self)._search(args, offset, limit=None,
                                                          order=order, count=count,
                                                          access_rights_uid=access_rights_uid)
            products = self.env['product.product'].browse(results)
            quant_object = self.env['stock.quant']
            return products.filtered(
                lambda product: quant_object._get_available_quantity(
                    product_id=product,
                    location_id=location_id) > 0
            ).ids
        return super(ProductProduct, self)._search(
            args,
            offset,
            limit,
            order,
            count,
            access_rights_uid
        )
