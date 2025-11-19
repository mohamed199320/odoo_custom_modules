# -*- coding: utf-8 -*-

from odoo import models, fields, api

class mrp_error(models.Model):
    _name = 'maint.cat.error'
    name = fields.Selection([('machine', 'Machine'),('utilite', 'Utilité')], 'State',default='machine')