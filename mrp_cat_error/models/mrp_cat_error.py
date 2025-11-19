# -*- coding: utf-8 -*-

from odoo import models, fields, api

class mrp_error(models.Model):
    _name = 'mrp.cat.error'
    name = fields.Char(string='Catégorie', required=True)
