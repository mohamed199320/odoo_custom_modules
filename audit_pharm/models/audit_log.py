# -*- coding: utf-8 -*-

from odoo import models, fields, api


class AuditLog(models.Model):
    _name = 'audit.log'

    user_id = fields.Many2one(
        'res.users', string='User'
    )
    record_model = fields.Char(
        string='Record Model'
    )
    record_id = fields.Integer(
        string='Record ID'
    )
    note = fields.Text(
        string='Note'
    )
    old_values = fields.Char(
        string='Old values'
    )
    new_values = fields.Char(
        string='New values'
    )
    partner_id = fields.Many2one(
        "res.partner",
        string="Partner"
    )
    product_id = fields.Many2one(
        "product.product",
        string="Product Variant"
    )
    product_tmpl_id = fields.Many2one(
        "product.template",
        string="Product"
    )
    lot_id = fields.Many2one(
        "stock.production.lot",
        string="Lot"
    )
    quantity = fields.Float(
        string="Quantity"
    )
    type = fields.Selection([
        ('lot_transfer', 'Lot transfer'),
        ('lot', 'Lot'),
        ('transfer', 'Transfer'),
        ('product', 'Product editing'),
        ('partner', 'Partner editing'),
        ('others', 'Others')],
        string="Type",
        default="others"
    )

    @api.model
    def create(self, vals):
        id = vals.get('record_id')
        if id:
            if vals.get('record_model') == 'product.product':
                vals['product_id'] = id
            elif vals.get('record_model') == 'res.partner':
                vals['partner_id'] = id
            elif vals.get('record_model') == 'product.template':
                vals['product_tmpl_id'] = id
            elif vals.get('record_model') == 'stock.production.lot':
                vals['lot_id'] = id
                vals['product_id'] = self.env['stock.production.lot'].browse(id).product_id.id
        super(AuditLog, self).create(vals)
