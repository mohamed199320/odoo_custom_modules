# -*- coding:utf-8 -*-
from odoo import models, fields, api
import pdb
from datetime import datetime
from odoo.tools import DEFAULT_SERVER_DATETIME_FORMAT


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.multi
    def print_order(self):
        return self.env.ref('purchase.report_purchase_quotation').report_action(docids=[self.id])

    proc_order_id = fields.Many2many("internal.procurement.order",
                                     string="Demande d'approvisionnement",
                                     domain=[('state', '=', 'all_done')],
                                     default=lambda self: self._context.get('proc_order_id')[0][2] if self._context.get('proc_order_id') else False)

    @api.onchange('partner_id')
    def on_partner_id_change(self):
        if self.partner_id:
            for line in self.order_line:
                seller = self.product_id._select_seller(
                    partner_id=self.partner_id,
                    quantity=line.product_qty,
                    date=line.order_id.date_order and line.order_id.date_order[:10],
                    uom_id=line.product_uom)

                if seller or not line.date_planned:
                    line.date_planned = line._get_date_planned(seller).strftime(DEFAULT_SERVER_DATETIME_FORMAT)

                if not seller:
                    return

                price_unit = self.env['account.tax']._fix_tax_included_price_company(seller.price,
                                                                                     line.product_id.supplier_taxes_id,
                                                                                     line.taxes_id,
                                                                                     line.company_id) if seller else 0.0
                if price_unit and seller and line.order_id.currency_id and seller.currency_id != line.order_id.currency_id:
                    price_unit = seller.currency_id.compute(price_unit, line.order_id.currency_id)

                if seller and line.product_uom and seller.product_uom != line.product_uom:
                    price_unit = seller.product_uom._compute_price(price_unit, line.product_uom)

                line.price_unit = price_unit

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
        for proc in self.proc_order_id:
            for line in proc.order_line:
                if date and line.date_dispo and line.date_dispo < date:
                    date = line.date_dispo
                elif not date:
                    date = line.date_dispo
        return date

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

