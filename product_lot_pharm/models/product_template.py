# -*- coding: utf-8 -*-

from odoo import models, api, fields, _
from datetime import timedelta


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    tracking = fields.Selection([
        ('serial', 'By Unique Serial Number'),
        ('lot', 'By Lots'),
        ('none', 'No Tracking')], string="Tracking",
        help="Ensure the traceability of a "
             "storable product in your warehouse.",
        default='lot', required=True)
