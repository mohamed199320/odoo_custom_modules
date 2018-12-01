# -*- coding: utf-8 -*-

from odoo import models, fields, _


class StockLocation(models.Model):
    _inherit = 'stock.location'

    allow_expired_lot_transfer = fields.Boolean("Allow transfer of expired lots?",
                                                help="If this field is checked, odoo will allow "
                                                     "transfer of expired lots on this location",
                                                track_visibility='always')