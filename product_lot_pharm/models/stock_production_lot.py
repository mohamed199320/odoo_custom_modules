# -*- coding: utf-8 -*-

from odoo import models, api, _
from datetime import timedelta


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    @api.onchange('life_date')
    def on_life_date_change(self):
        if self.life_date and self.product_id:
            self.use_date = self.life_date + timedelta(
                days=self.product_id.use_time)
            self.removal_date = self.life_date + timedelta(
                days=self.product_id.removal_time)
            self.alert_date = self.life_date + timedelta(
                days=self.product_id.alert_time)

