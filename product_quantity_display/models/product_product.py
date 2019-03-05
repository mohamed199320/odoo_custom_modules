# -*- coding: utf-8 -*-

from odoo import models, api


class Product(models.Model):
    _inherit = 'product.product'

    @api.multi
    def name_get(self):
        context = self.env.context
        stock_quant = self.env['stock.quant']
        product_names = super(Product, self).name_get()
        if self._context.get('display_qty_on_name'):
            results = []
            for product_name in product_names:
                product = self.env['product.product'].browse(product_name[0])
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
                if product.type == 'product':
                    name = '%s | %s %s' % (
                        product_name[1],
                        '{0:,.2f}'.format(available_qty),
                        product.uom_id.name if product.uom_id else ''
                    )
                else:
                    name = product_name[1]
                results.append((product.id, name))
            return results
        return product_names

    # @api.model
    # def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
    #     context = self.env.context
    #     categ_ref = context.get('categ_ref')
    #     category_type_id = False
    #     if categ_ref:
    #         category_type_id = self.env.ref(categ_ref)
    #     if context.get('dont_display_allowance'):
    #         args.append(('is_allowance', '=', False))
    #     if category_type_id:
    #         args.append(('categ_id', '=', category_type_id.id))
    #     results = super(Product, self)._search(
    #         args=args,
    #         offset=offset,
    #         order=order,
    #         count=count,
    #         access_rights_uid=access_rights_uid
    #     )
    #     if context.get('display_qty_on_name'):
    #         filtered_results = []
    #         warehouse = context.get('warehouse_id')
    #         location = context.get('location_id')
    #         location_id = False
    #         if warehouse or location:
    #             location_id = self.env['stock.location'].browse(location) if location else \
    #                 self.env['stock.warehouse'].browse(warehouse).view_location_id
    #         stock_quant = self.env['stock.quant']
    #         for res in results:
    #             product = self.env['product.product'].browse(res)[0]
    #             if product.type == 'service':
    #                 filtered_results.append(product.id)
    #             else:
    #                 if location_id:
    #                     quantity = stock_quant._get_available_quantity(
    #                         product_id=product,
    #                         location_id=location_id
    #                     )
    #                     if quantity > 0:
    #                         filtered_results.append(product.id)
    #                 elif product.qty_available > 0:
    #                     filtered_results.append(product.id)
    #         return filtered_results
    #     return results

    @api.model
    def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
        context = self.env.context
        categ_ref = context.get('categ_ref')
        category_type_id = False
        if categ_ref:
            category_type_id = self.env.ref(categ_ref)
        if context.get('dont_display_allowance'):
            args.append(('is_allowance', '=', False))
        if category_type_id:
            args.append(('categ_id', '=', category_type_id.id))

        if context.get('display_qty_on_name'):
            warehouse = context.get('warehouse_id')
            location = context.get('location_id')
            location_id = False
            if warehouse or location:
                location_id = self.env['stock.location'].browse(location) if location else \
                    self.env['stock.warehouse'].browse(warehouse).view_location_id
            stock_quant = self.env['stock.quant']

            def check_product_on_location(product, location_src_id):
                if product.type == 'service' or not location_src_id or (location_src_id and location_src_id.usage != 'internal'):
                    return True
                quantity = stock_quant._get_available_quantity(
                    product_id=product,
                    location_id=location_src_id
                )
                if quantity > 0:
                    return True

            filtered_results = self.env['product.product'].with_context({}).search(
                args=args,
                offset=offset,
                limit=limit,
                order=order,
            ).filtered(
                lambda product: check_product_on_location(product, location_id)
            ).ids
            if count:
                return len(filtered_results)
            return filtered_results
        return super(Product, self)._search(
            args=args,
            offset=offset,
            order=order,
            count=count,
            access_rights_uid=access_rights_uid
        )
