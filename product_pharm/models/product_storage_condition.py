# -*- coding: utf-8 -*-

from odoo import fields, models


class ProductStorageRuleLine(models.Model):
    _name = 'storage.rules.line'
    _description = 'Product storage rule line'

    product_tmpl_id = fields.Many2one(
        'product.template',
        string='Product',
        required=True
    )
    storage_rule_id = fields.Many2one(
        'storage.rules',
        string='Condition',
        required=True
    )
    value = fields.Char(
        string='Value',
        required=True
    )

    _sql_constraints = [
        ('storage_condition_uniq', 'unique(product_tmpl_id, storage_condition_id)',
         u'Storage condition value must be unique per product!')
    ]


class ProductStorageRule(models.Model):
    _name = 'storage.rules'
    _description = 'Product storage rule'
    _rec_name = "name"

    name = fields.Char(
        string='Name',
        required=True
    )

    _sql_constraints = [
        ('name_uniq', 'unique(name)',
         u'Name must be unique !')
    ]

