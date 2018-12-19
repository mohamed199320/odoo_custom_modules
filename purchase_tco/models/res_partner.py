# -*- coding:utf-8 -*-
from odoo import models, fields, api


class Partner(models.Model):
    _inherit = "res.partner"

    valuation_value_ids = fields.One2many('valuation.value', 'partner_id', 'Valuations')