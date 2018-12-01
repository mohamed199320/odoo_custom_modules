# -*- coding: utf-8 -*-

from odoo import fields, models, api, _
from lxml import etree
from odoo.addons import decimal_precision as dp


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    dci = fields.Many2one(
        'product.dci',
        string='D.C.I',
        track_visibility='always',
        copy = False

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

