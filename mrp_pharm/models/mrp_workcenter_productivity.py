# -*- coding:utf-8 -*-

from odoo import models, fields


class Production(models.Model):
    _inherit = "mrp.workcenter.productivity"

    duration = fields.Float(
        'Duration',
        compute='_compute_duration',
        store=True,
        readonly=False
    )
