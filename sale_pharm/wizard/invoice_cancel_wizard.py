# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class InvoiceCancelWizard(models.TransientModel):
    _name = "invoice.cancel.wizard"

    picking_id = fields.Many2one('stock.picking', 'Delivery')
    sale_order_id = fields.Many2one('sale.order', 'Sale order')
    return_picking_id = fields.Many2one('stock.picking', 'Delivery return')
    invoice_id = fields.Many2one('account.invoice', 'Invoice')
    canceling_type = fields.Selection([
        ('cancel_delivery', 'Cancel Invoice & Delivery'),
        ('cancel_invoice', 'Cancel Invoice Only'),
    ],
        default='cancel_invoice',
        readonly=False
    )

    def do_action(self):
        if self.invoice_id and self.sale_order_id:
            if self.canceling_type == 'cancel_delivery':
                self.action_cancel_delivery()
                return self.action_create_return()
            # self.sale_order_id.action_view_delivery
            return {'type': 'ir.actions.act_window_close'}
        raise UserError(_(
            "Can not cancel this delivery, Please do that manually"
        ))

    def action_cancel_delivery(self):
        self.sale_order_id.picking_ids.filtered(
            lambda picking: picking.state in ('assigned', 'confirmed', 'partially_available', 'draft', 'waiting')
        ).action_cancel()

    def action_create_return(self):
        picking_ids = self.sale_order_id.picking_ids.filtered(
            lambda picking: picking.state == 'done'
        )
        return {
            'name': _('Reverse Transfer'),
            'view_mode': 'form',
            'res_model': 'stock.return.picking',
            'view_id': False,
            'views': [
                (self.env.ref('stock.view_stock_return_picking_form').id, 'form'),
            ],
            'target': 'new',
            'type': 'ir.actions.act_window',
            'context': {
                'active_id': picking_ids[0].id
            }
        }
