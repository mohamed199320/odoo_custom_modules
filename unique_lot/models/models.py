# -*- coding: utf-8 -*-

from odoo import models, fields, api

class unique_lot(models.Model):
    _inherit="stock.production.lot"
    _sql_constraints = [
        ('name_uniq_lot', 'UNIQUE (name)', 'Numero de serie doit etre unique !')
    ]