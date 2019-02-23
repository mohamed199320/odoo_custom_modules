# -*- coding: utf-8 -*-

from odoo import models, fields, api


class ProductProduct(models.Model):
    _inherit = 'product.product'

    @api.multi
    def name_get(self):
        context = self.env.context
        location_id = self.env['stock.location'].browse(self.env.context.get('searched_location'))
        if context.get('laboratory'):
            results = []
            quant_object = self.env['stock.quant']
            for line in self:
                available_qty = quant_object._get_available_quantity(
                    product_id=line,
                    location_id=location_id,
                )
                name = '%s | %s %s' % (line.display_name,
                                       '{0:,.2f}'.format(available_qty),
                                       line.uom_id.name or ''
                                       )
                results.append((line.id, name))
            return results
        return super(ProductProduct, self).name_get()
