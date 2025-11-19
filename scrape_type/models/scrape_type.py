# -*- coding: utf-8 -*-

from odoo import models, fields, api

class scrape_type(models.Model):
     _name = 'scrape.type'
     name = fields.Char('Type du Rebut')

     _sql_constraints = [('unique_name', 'unique(name)', 'It is already exists!')]