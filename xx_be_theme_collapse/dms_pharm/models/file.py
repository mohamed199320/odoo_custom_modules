
from odoo import models, api, fields


class File(models.Model):
    _inherit = 'muk_dms.file'

    model_type = fields.Selection([
        ('lot', 'Lots'),
        ('invoice', 'Invoice'),
        ('production', 'Production'),
        ('picking', 'Transfer'),
    ])

    lot_ids = fields.Many2many('stock.production.lot', string='Lots')
    invoice_id = fields.Many2one('account.invoice', string='Invoice')
    production_id = fields.Many2one('mrp.production', string='Production')
    picking_id = fields.Many2one('stock.picking', string='Transfer')

    @api.onchange('model_type')
    def on_model_type_change(self):
        self.lot_ids = self.invoice_id = self.production_id = self.picking_id = False
