# -*- coding: utf-8 -*-

from datetime import date

from dateutil.relativedelta import *

from odoo import models, fields


class SaleJournalWizard(models.TransientModel):
    _name = "sale.journal.wizard"

    date_from = fields.Date("From Date", required=True, default=date.today().replace(day=1))
    date_to = fields.Date("To Date", required=True, default=date.today().replace(day=1) + relativedelta(day=31))

    def get_data(self):
        lines = []
        warehouse_totals = {}
        warehouse_ids = self.env['stock.warehouse'].search([('id', 'in', [1, 3])])
        invoice_ids = self.env['account.invoice'].search([
            ('type', 'in', ['out_invoice', 'out_refund']),
            ('state', 'not in', ['draft', 'cancel']),
            ('date_invoice', '<=', self.date_to),
            ('date_invoice', '>=', self.date_from)
        ], order="type,date_invoice")
        for warehouse in warehouse_ids:
            warehouse_totals[str(warehouse.id)] = {
                'name': warehouse.name,
                'total': 0,
                'untaxed': 0,
                'tax': 0,
            }
        for invoice in invoice_ids:
            amount_untaxed = invoice.amount_untaxed
            amount_total = invoice.amount_total
            amount_tax = invoice.amount_tax
            if invoice.type == 'out_refund':
                amount_untaxed = -invoice.amount_untaxed
                amount_total = -invoice.amount_untaxed
                amount_tax = -invoice.amount_tax
            lines.append({
                'partner_id': invoice.partner_id.id,
                'partner_name': invoice.partner_id.name,
                'warehouse_id': invoice.partner_id.warehouse_id.id,
                'warehouse_name': invoice.partner_id.warehouse_id.name,
                'invoice_number': invoice.number,
                'invoice_date': invoice.date_invoice.strftime('%d/%m/%Y'),
                'invoice_amount_total': amount_total,
                'invoice_amount_untaxed': amount_untaxed,
                'invoice_amount_tax': amount_tax,
            })
            warehouse_totals[str(invoice.partner_id.warehouse_id.id)]['total'] += amount_total
            warehouse_totals[str(invoice.partner_id.warehouse_id.id)]['tax'] += amount_tax
            warehouse_totals[str(invoice.partner_id.warehouse_id.id)]['untaxed'] += amount_untaxed
        return {
            'lines': lines,
            'totals': warehouse_totals,
            'date_from': str(self.date_from),
            'date_to': str(self.date_to),
            'warehouse_ids': warehouse_ids.ids,
        }

    def print_pdf_report(self):
        data = self.get_data()
        return self.env.ref('sale_pharm.sale_journal_report').report_action([], data=data)
