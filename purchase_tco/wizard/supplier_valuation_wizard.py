# -*- coding:utf-8 -*-

from odoo import models, fields, api


class SupplierValuationWizard(models.TransientModel):
    _name = "supplier.valuation.wizard"

    partner_id = fields.Many2one('res.partner', 'Supplier', readonly=True)
    picking_id = fields.Many2one('stock.picking', 'Picking', readonly=True)
    line_ids = fields.One2many('supplier.valuation.line.wizard', 'wizard_id', 'Valuations')

    @api.onchange('partner_id')
    def on_partner_id_change(self):
        factor_ids = self.partner_id.mapped('valuation_ids.valuation_factor_id')
        if not factor_ids:
            factor_ids = self.env['valuation.factor'].search([])
        self.line_ids = [
            (0, 0, {'valuation_factor_id': factor.id, 'value': 5}) for factor in factor_ids
        ]

    @api.multi
    def save_action(self):
        supplier_valuation_object = self.env['supplier.valuation']
        supplier_valuation_mark_object = self.env['supplier.valuation.mark']
        valuation_ids = self.partner_id.mapped('valuation_ids')
        factor_ids = valuation_ids.mapped('valuation_factor_id')
        for line in self.line_ids:
            if line.valuation_factor_id not in factor_ids:
                supplier_valuation = supplier_valuation_object.create({
                    'partner_id': self.partner_id.id,
                    'valuation_factor_id': line.valuation_factor_id.id,
                })
                supplier_valuation_mark_object.create({
                    'supplier_valuation_id': supplier_valuation.id,
                    'picking_id': self.picking_id.id,
                    'value': line.value
                })
            else:
                supplier_valuation_mark_object.create({
                    'supplier_valuation_id': valuation_ids.filtered(
                        lambda valuation: valuation.valuation_factor_id == line.valuation_factor_id)[0].id,
                    'picking_id': self.picking_id.id,
                    'value': line.value
                })


class SupplierValuationLineWizard(models.TransientModel):
    _name = "supplier.valuation.line.wizard"

    wizard_id = fields.Many2one('supplier.valuation.wizard', 'Wizard')
    valuation_factor_id = fields.Many2one('valuation.factor', 'Factor', required=True)
    value = fields.Integer('Value', default=1, required=True)
