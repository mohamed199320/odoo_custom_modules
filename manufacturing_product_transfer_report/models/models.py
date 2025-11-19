# -*- coding: utf-8 -*-

from odoo import models, fields, api

# class manufacturing_product_transfer_report(models.Model):
#     _name = 'manufacturing_product_transfer_report.manufacturing_product_transfer_report'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         self.value2 = float(self.value) / 100