# -*- coding: utf-8 -*-

from odoo import models, fields, api

class maint_inter_type(models.Model):
     _name = 'maint.inter.type'
     name = fields.Char('Type')
