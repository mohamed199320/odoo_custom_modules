# -*- coding: utf-8 -*-

from odoo import models, fields, api

class mrp_error(models.Model):
    _name = 'mrp.error'
    name = fields.Char(string='Code', required=True)
    description = fields.Text(string='Arret', required=True)
    cat_id = fields.Many2one('mrp.cat.error', string='Catégorie',required="True")
