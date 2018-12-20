# -*- coding: utf-8 -*-

from odoo import models, api


class Product(models.Model):
    _inherit = 'product.product'

    def get_available_qty_in_warehouse(self, product_id, warehouse=False):
        return sum(self.env['stock.quant'].search([
            ('product_id', '=', product_id)
        ]).filtered(
            lambda quant: quant.location_id.usage == 'internal' and (str(quant.location_id.display_name).startswith(
                str(warehouse.code)) if warehouse else True)
                          and quant.lot_id.expiry_state != 'expired'
        ).mapped('quantity'))

    @api.multi
    def name_get(self):
        context = self.env.context
        if self._context.get('display_qty_on_name'):
            results = []
            for product in self:
                warehouse = self.env['stock.warehouse'].browse(context.get('warehouse_id'))
                if warehouse:
                    warehouse = warehouse[0]
                available_qty = self.get_available_qty_in_warehouse(product.id, warehouse)
                name = '%s | %s %s' % (
                    product.display_name,
                    # '{:,}'.format(available_qty).replace(',', ' '),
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
            limit=limit,
            order=order,
            count=count,
            access_rights_uid=access_rights_uid
        )
        context = self.env.context
        if context.get('display_qty_on_name'):
            filtered_results = []
            warehouse = self.env['stock.warehouse'].browse(context.get('warehouse_id'))
            if warehouse:
                warehouse = warehouse[0]
            category_type_id = self.env.ref('product_pharm.product_category_type_pf')
            for res in results:
                product = self.env['product.product'].browse(res)[0]
                if category_type_id == product.categ_id.type_id or product.type == 'service':
                    quantity = self.get_available_qty_in_warehouse(product.id, warehouse)
                    if quantity > 0 or product.type == 'service':
                        filtered_results.append(product.id)
            return filtered_results
        return results
