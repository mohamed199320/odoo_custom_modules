# -*- coding: utf-8 -*-

from odoo import models, fields, api
class inherit_hr_epmoye(models.Model):
    _inherit = 'hr.employee'
    signature = fields.Binary(string="Signature")
