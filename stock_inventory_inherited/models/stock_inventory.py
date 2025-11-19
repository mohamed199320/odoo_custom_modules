# -*- coding: utf-8 -*-

from odoo import models, fields, api

class stock_inventory_inherited(models.Model):
    _inherit = ['stock.inventory','mail.thread', 'mail.activity.mixin', 'portal.mixin']