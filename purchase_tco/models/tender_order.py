# -*- coding:utf-8 -*-

# -*- coding:utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class TenderOrder(models.Model):
    _name = "tender.order"
    _rec_name = 'name'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char("Reference", size=64, required=True, readonly=True,
                       default=lambda self: self.env['ir.sequence'].next_by_code('tender.order'))
    state = fields.Selection([
        ('opened', 'Opened'),
        ('closed', 'Closed')
    ],
        string="Status",
        default='opened',
        copy=False,
        store=True,
        readonly=True,
        track_visibility='onchange'
    )
    date = fields.Date("Date", required=True, states={'closed': [('readonly', True)]},)
    procurement_ids = fields.Many2many("internal.procurement.order",
                                       "tender_procurement_rel",
                                       domain=[('state', 'in', ['all_done'])],
                                       states={'closed': [('readonly', True)]},
                                       string="Procurements")
    purchase_order_ids = fields.Many2many("purchase.order",
                                          "tender_purchase_order_rel",
                                          states={'closed': [('readonly', True)]},
                                          string="Purchase Orders")

    valuation_coefficient_ids = fields.One2many('valuation.coefficient',
                                                'tender_order_id',
                                                states={'closed': [('readonly', True)]},
                                                string='Valuations')

    @api.onchange('procurement_ids')
    def on_procurement_ids_change(self):
        res = {
            'domain': {
                'purchase_order_ids': []
            }
        }
        if self.procurement_ids:
            res['domain']['purchase_order_ids'] = [('proc_order_id', 'in', self.procurement_ids.ids)]
        return res

    @api.multi
    def calculate_best_offer(self):
        data = {
            'purchase_order_ids': [order.id for order in self.purchase_order_ids]
        }
        return self.env.ref('purchase_tco.purchase_tco_pdf').report_action([], data=data)

    @api.multi
    def print_orders(self):
        if not self.purchase_order_ids:
            raise UserError(_("No price request is selected !"))
        return self.env.ref('purchase.report_purchase_quotation').report_action(
            docids=[order.id for order in self.purchase_order_ids])

    @api.multi
    def close_tender_order(self):
        self.state = 'closed'
