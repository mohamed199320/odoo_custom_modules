# -*- coding:utf-8 -*-

from datetime import timedelta

from odoo import models, fields, api, _
from odoo.addons import decimal_precision as dp


class BOM(models.Model):
    _inherit = "mrp.bom"

    transfer_type_id = fields.Many2one(
        'stock.picking.type',
        'Picking Type'
        #default=lambda self: self.env.ref('mrp_pharm.production_picking_type')
    )
    amm = fields.Float(
        string='Lot size', digits=dp.get_precision('Product Price'))

    product_qty = fields.Float(
        'Base unit', default=1.0,
        digits=dp.get_precision('Unit of Measure'), required=True)

    @api.model
    def create(self, values):
        record = super(BOM, self).create(
            values
        )
        record.update({
            'active': False
        })
        activity_env = self.env['mail.activity']
        activity_type = self.env.ref("mrp_pharm.bom_activity_type")
        model = self.env['ir.model'].search([('model', "=", self._name)], limit=1)
        for user in self.env['res.users'].search([]).filtered(
                lambda u: u.has_group('product_pharm.product_quality_manager')):
            data = {
                'res_id': record.id,
                'res_model_id': model.id,
                'activity_type_id': activity_type.id,
                'note': _('New BOM %s was created by %s. Please check this BOM then enable it')
                        % ('(%s)' % record.display_name if record.display_name else '', self.env.user.name),
                'summary': _('New BOM was created'),
                'user_id': user.id,
                'date_deadline': fields.datetime.today() + timedelta(days=10)
            }
            activity_env.sudo().create(data)
        return record
