# -*- coding: utf-8 -*-

from odoo import models, fields, api

class mrp_slect_error(models.Model):
    _name = 'mrp.slect.error'

    cat_id = fields.Many2one('mrp.cat.error',
                             string="Catégorie",
                             required="True"
                             )

    error_id = fields.Many2one('mrp.error',
                               domain="[('cat_id', '=', cat_id)]",
                               string = "Code",
                               required="True"
                               )

    description = fields.Text(related='error_id.description',store=True ,string='Arrét')

    time = fields.Integer(string='Temps perdu en minute',
                          required="True")

    note = fields.Text(string='Note:')


