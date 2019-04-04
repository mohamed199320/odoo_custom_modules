# -*- coding:utf-8 -*-

from odoo import models, fields


class Production(models.Model):
    _inherit = "mrp.production"

    campaign_id = fields.Many2one(
        'mrp.campaign',
        string='Campaign'
    )

    def get_lot_life_date(self):
        return self.lot_life_date.strftime('%d/%m/%Y')

    def get_lot_production_date(self):
        return self.lot_production_date.strftime('%d/%m/%Y')
