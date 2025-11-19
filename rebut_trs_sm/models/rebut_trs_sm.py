# -*- coding: utf-8 -*-

from odoo import models, fields, api

class rebut_trs_sm(models.Model):
    _name = 'rebut.trs.sm'


    type_id = fields.Many2one('scrape.type','Type')
    qty = fields.Integer('Qte')
