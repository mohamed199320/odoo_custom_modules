# -*- coding: utf-8 -*-

from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    dci = fields.Many2one(
        'product.dci',
        string='D.C.I',
        track_visibility='always',
        copy=False
    )
    pharmaceutical_form = fields.Many2one(
        'pharmaceutical.form',
        string='Pharmaceutical form',
        track_visibility='always',
        copy=False

    )
    maker_ids = fields.Many2many(
        'product.maker',
        string='Maker',
        track_visibility='always',
        copy=False
    )
    type_id = fields.Many2one(
        'product.category.type',
        string='Type',
        related="categ_id.type_id",
        track_visibility='always', track_sequence=1,
    )

    storage_rule_ids = fields.One2many(
        'storage.rules.line',
        'product_tmpl_id',
        string='Storage rules',
        copy=False,
        required=True,
    )
