# -*- coding: utf-8 -*-

from datetime import timedelta

from odoo import models, api, fields, _
from odoo.exceptions import ValidationError


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    can_edit_life_date = fields.Boolean(
        string='Can edit life date',
        compute='_compute_life_date_access_rights',
        default=lambda self: self.env.user.has_group('product_lot_pharm.quality_assurance_user')
    )
    ref = fields.Char(
        'Supplier Reference',
        help="Internal reference number in case it differs from the manufacturer's lot/serial number"
    )
    _sql_constraints = [
        (
            'code_uniq',
            'unique(name)',
            _('Lot Number must be unique !')
        ),
    ]

    @api.model
    def create(self, vals):
        name = vals.get('name')
        if name:
            lot_id = self.env['stock.production.lot'].search([('name', '=', name)], limit=1)
            if lot_id:
                raise ValidationError(
                    _('Lot code %s is already used by product %s') % (
                        name,
                        lot_id.product_id.display_name
                    )
                )
        return super(StockProductionLot, self).create(vals)

    def _compute_life_date_access_rights(self):
        user = self.env.user
        quality_access = 'product_lot_pharm.quality_assurance_user'
        for product in self:
            product.can_edit_life_date = user.has_group(quality_access)

    @api.onchange('life_date')
    def on_life_date_change(self):
        if self.life_date and self.product_id:
            self.use_date = self.life_date - timedelta(
                days=self.product_id.use_time or 0)
            self.removal_date = self.life_date - timedelta(
                days=self.product_id.removal_time or 0)
            self.alert_date = self.life_date - timedelta(
                days=self.product_id.alert_time or 0)
