# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class PickingType(models.Model):
    _inherit = "stock.picking.type"

    @api.model
    def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
        context = self.env.context
        uid = context.get('uid')
        picking_types = self.env.user.default_picking_type_ids.ids
        if uid != 2:
            args.append(('id', 'in', picking_types))
        return super(PickingType, self)._search(
            args=args,
            offset=offset,
            limit=limit,
            order=order,
            count=count,
            access_rights_uid=access_rights_uid
        )
