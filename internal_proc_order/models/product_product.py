# -*- coding:utf-8 -*-

from odoo import models, api


class Product(models.Model):
    _inherit = 'product.product'

    # @api.model
    # def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
    #     results = super(Product, self)._search(
    #         args=args,
    #         offset=offset,
    #         limit=limit,
    #         order=order,
    #         count=count,
    #         access_rights_uid=access_rights_uid
    #     )
    #     context = self.env.context
    #     if context.get('procurement'):
    #         filtered_results = []
    #         category_type_id = self.env.ref('product_pharm.product_category_type_pf')
    #         for res in results:
    #             product = self.env['product.product'].browse(res)[0]
    #             if category_type_id != product.categ_id.type_id:
    #                 filtered_results.append(product.id)
    #         return filtered_results
    #     return results

    @api.model
    def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
        context = self.env.context
        if context.get('procurement'):
            category_type_id = self.env.ref('product_pharm.product_category_type_pf')
            filtered_results = self.env['product.product'].with_context({}).search(
                args=args,
                offset=offset,
                limit=limit,
                order=order,
            ).filtered(
                lambda product: category_type_id != product.categ_id.type_id
            ).ids
            if count:
                return len(filtered_results)
            return filtered_results

        return super(Product, self)._search(
            args=args,
            offset=offset,
            limit=limit,
            order=order,
            count=count,
            access_rights_uid=access_rights_uid
        )
