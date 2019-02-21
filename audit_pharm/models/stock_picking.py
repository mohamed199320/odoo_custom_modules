# -*- coding: utf-8 -*-

from odoo import models, api, _


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    @api.model
    def create(self, vals_list):
        record = super(StockPicking, self).create(vals_list)
        self.env['audit.log'].sudo().create({
            'user_id': self.env.uid,
            'record_model': 'stock.picking',
            'record_id': record.id,
            'note': str(self._context.get('note')),
            'new_values': _('Create'),
            'type': 'transfer'
        })
        return record

    @api.multi
    def write(self, vals):
        for picking in self:
            old_values = {}
            for key in vals.keys():
                old_values[key] = picking.mapped(key)
            self.env['audit.log'].sudo().create({
                'user_id': self.env.uid,
                'record_model': 'stock.picking',
                'record_id': picking.id,
                'note': str(self._context.get('note')),
                'old_values': str(old_values),
                'new_values': str(vals),
                'type': 'transfer'
            })
        super(StockPicking, self).write(vals)
