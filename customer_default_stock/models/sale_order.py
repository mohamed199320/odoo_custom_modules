# -*- coding: utf-8 -*-

from odoo import api, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    @api.onchange('partner_id')
    def on_partner_id_change(self):
        if self.partner_id:
            self.warehouse_id = self.partner_id.warehouse_id
        else:
            self.warehouse_id = False
