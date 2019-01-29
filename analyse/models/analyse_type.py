# -*- coding: utf-8 -*-

from odoo import models, fields, api


class AnalyseType(models.Model):
    _name = 'analyse.type'
    _rec_name = 'name'

    name = fields.Char('Name')
