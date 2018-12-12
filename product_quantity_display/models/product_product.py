# -*- coding: utf-8 -*-

from odoo import models, api


class Product(models.Model):
    _inherit = 'product.product'

    @api.multi
    def name_get(self):
        context = self.env.context
        if not context.get('display_qty_on_name'):
            return super(Product, self).name_get()
        return [(
            product.id,
            '{0} | {1} {2}'.format(
                product.display_name,
                product.qty_available,
                product.uom_id.name if product.uom_id else ''
            ) if product.type == 'product' else product.display_name
        ) for product in self]

    @api.model
    def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
        if self.env.context.get('display_qty_on_name'):
            args.append('|')
            args.append(('type', '=', 'service'))
            args.append(('qty_available', '>', 0))
        return super(Product, self)._search(
            args=args,
            offset=offset,
            limit=limit,
            order=order,
            count=count,
            access_rights_uid=access_rights_uid
        )
