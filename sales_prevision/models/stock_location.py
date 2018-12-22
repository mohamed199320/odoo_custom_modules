# -*- coding:utf-8 -*-

from odoo import models, fields, api


class StockLocation(models.Model):
    _inherit = "stock.location"

    is_sale_location = fields.Boolean('Is sale location?')
