# -*- coding:utf-8 -*-

from odoo import models, fields


class Production(models.Model):
    _inherit = "mrp.production"

    campaign_id = fields.Many2one(
        'mrp.campaign',
        string='Campaign'
    )
