# -*- coding: utf-8 -*-

from odoo import models, api


class Product(models.Model):
    _inherit = 'product.product'

    @api.multi
    def name_get(self):
        context = self.env.context
        stock_quant = self.env['stock.quant']
        if self._context.get('display_qty_on_name'):
            results = []
            for product in self:
                warehouse = context.get('warehouse_id')
                location = context.get('location_id')
                location_id = False
                if warehouse or location:
                    location_id = self.env['stock.location'].browse(location) if location else \
                        self.env['stock.warehouse'].browse(warehouse).view_location_id
                available_qty = product.qty_available
                if location_id:
                    available_qty = stock_quant._get_available_quantity(
                        product_id=product,
                        location_id=location_id
                    )
                name = '%s | %s %s' % (
                    product.display_name,
                    '{0:,.2f}'.format(available_qty),
                    product.uom_id.name if product.uom_id else ''
                ) if product.type == 'product' else product.display_name
                results.append((product.id, name))
            return results
        return super(Product, self).name_get()

    @api.model
    def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
        results = super(Product, self)._search(
            args=args,
            offset=offset,
            order=order,
            count=count,
            access_rights_uid=access_rights_uid
        )
        context = self.env.context
        if context.get('display_qty_on_name'):
            filtered_results = []
            warehouse = context.get('warehouse_id')
            location = context.get('location_id')
            location_id = False
            if warehouse or location:
                location_id = self.env['stock.location'].browse(location) if location else \
                    self.env['stock.warehouse'].browse(warehouse).view_location_id
            categ_ref = context.get('categ_ref')
            category_type_id = False
            if categ_ref:
                category_type_id = self.env.ref(categ_ref)
            stock_quant = self.env['stock.quant']
            if categ_ref:
                for res in results:
                    product = self.env['product.product'].browse(res)[0]
                    if category_type_id == product.categ_id.type_id or product.type == 'service':
                        quantity = product.qty_available or 0
                        if location_id:
                            quantity = stock_quant._get_available_quantity(
                                product_id=product,
                                location_id=location_id
                            )
                        if quantity > 0 or product.type == 'service':
                            filtered_results.append(product.id)
                return filtered_results
        return results
