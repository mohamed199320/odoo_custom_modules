# -*- coding:utf-8 -*-
from odoo import models, fields, api


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.multi
    def print_order(self):
        return self.env.ref('purchase.report_purchase_quotation').report_action(docids=[self.id])

    proc_order_id = fields.Many2many("internal.procurement.order",
                                     string="Procurement order",
                                     domain=[('state', '=', 'all_done')],
                                     default=lambda self: self._context.get('proc_order_id')[0][2] if self._context.get(
                                         'proc_order_id') else False)

    valuation_value_ids = fields.One2many("valuation.value", "purchase_order_id", string="Valuation")

    @api.onchange('proc_order_id')
    def on_procurements_change(self):
        new_lines = []
        for proc in self.proc_order_id:
            for line in proc.order_line:
                new_lines.append((0, 0, {'product_id': line.product_id,
                                         'name': line.description,
                                         'date_planned': line.date_dispo,
                                         'price_unit': line.initial_price,
                                         'product_uom': line.product_id.uom_po_id or line.product_id.uom_id,
                                         'product_qty': line.qty_uom}))
        self.date_planned = self.get_default_date_planned()
        self.order_line = new_lines

    @api.multi
    def get_default_date_planned(self):
        date = False
        for line in self.mapped('proc_order_id.order_line'):
            if date and line.date_dispo and line.date_dispo < date:
                date = line.date_dispo
            elif not date:
                date = line.date_dispo
        return date

    @api.onchange('partner_id')
    def on_partner_change(self):
        if not self.partner_id:
            self.valuation_value_ids = False
        else:
            values = []
            for valuation in self.partner_id.valuation_ids:
                values.append((0, 0, {
                    'partner_id': self.partner_id.id,
                    'valuation_factor_id': valuation.valuation_factor_id.id,
                    'value': valuation.global_mark,
                }))
            self.valuation_value_ids = values

    @api.depends('order_line.date_planned')
    def _compute_date_planned(self):
        for order in self:
            min_date = False
            for line in order.order_line:
                if not min_date or (line.date_planned and line.date_planned < min_date):
                    min_date = line.date_planned
            if min_date:
                order.date_planned = min_date

    @api.model
    def search(self, args, offset=0, limit=None, order=None, count=False):
        context = self._context or {}
        if context.get('proc_order_id'):
            args += [('state', 'in', ['draft'])]
        return super(PurchaseOrder, self).search(args, offset, limit, order, count=count)


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    initial_price = fields.Float('Initial Price')
