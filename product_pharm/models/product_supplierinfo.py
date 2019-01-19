# -*- coding: utf-8 -*-

from odoo import fields, models


class ProcurementType(models.Model):
    _name = 'procurement.type'
    _description = 'procurement type'

    name = fields.Char(
        string='Procurement type',
        required=True
    )


class SupplierInfo(models.Model):
    _inherit = "product.supplierinfo"

    procurement_type_ids = fields.Many2many(
        'procurement.type',
        string='Procurement Type',
    )
