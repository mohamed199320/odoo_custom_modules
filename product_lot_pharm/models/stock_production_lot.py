# -*- coding: utf-8 -*-

from datetime import timedelta

from odoo import models, api, fields


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    can_edit_life_date = fields.Boolean(
        string='Can edit life date',
        compute='_compute_life_date_access_rights',
        default=lambda self: self.env.user.has_group('product_lot_pharm.quality_assurance_user')
    )

    def _compute_life_date_access_rights(self):
        user = self.env.user
        quality_access = 'product_lot_pharm.quality_assurance_user'
        for product in self:
            product.can_edit_life_date = user.has_group(quality_access)

    @api.onchange('life_date')
    def on_life_date_change(self):
        if self.life_date and self.product_id:
            self.use_date = self.life_date - timedelta(
                days=self.product_id.use_time or 0)
            self.removal_date = self.life_date - timedelta(
                days=self.product_id.removal_time or 0)
            self.alert_date = self.life_date - timedelta(
                days=self.product_id.alert_time or 0)
