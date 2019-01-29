# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class PharmaceuticalForm(models.Model):
    _name = 'pharmaceutical.form'
    _description = 'Pharmaceutical form'

    name = fields.Char(
        string='Name',
        required=True
    )

    _sql_constraints = [
        ('name_uniq', 'unique(name)',
         u'Name must be unique !')
    ]
