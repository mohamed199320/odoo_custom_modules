# -*- coding: utf-8 -*-
from datetime import date
from dateutil.relativedelta import *
from odoo import models, fields, api


class SaleJournalWizard(models.TransientModel):
    _name = "sale.journal.excel.wizard"
    _description = "Sales Journal Excel Report Wizard"

    date_from = fields.Date(
        string="From Date",
        required=True,
        default=lambda self: date.today().replace(day=1))

    date_to = fields.Date(
        string="To Date",
        required=True,
        default=lambda self: date.today().replace(day=1) + relativedelta(day=31))

    def _get_invoices(self):
        """Get invoices based on selected date range"""
        return self.env['account.invoice'].search([
            ('type', 'in', ['out_invoice', 'out_refund']),
            ('state', 'not in', ['draft', 'cancel']),
            ('date_invoice', '<=', self.date_to),
            ('date_invoice', '>=', self.date_from)
        ], order="type,date_invoice")

    def _prepare_report_data(self):
        """Prepare data structure for the Excel report"""
        invoices = self._get_invoices()
        lines = []
        warehouse_totals = {}

        # Initialize warehouse totals
        warehouses = self.env['stock.warehouse'].search([])
        for wh in warehouses:
            warehouse_totals[wh.id] = {
                'name': wh.name,
                'total': 0.0,
                'untaxed': 0.0,
                'tax': 0.0,
            }

        # Process each invoice
        for inv in invoices:
            amount_untaxed = inv.amount_untaxed
            amount_total = inv.amount_total
            amount_tax = inv.amount_tax

            if inv.type == 'out_refund':
                amount_untaxed = -amount_untaxed
                amount_total = -amount_total
                amount_tax = -amount_tax

            wh_id = inv.partner_id.warehouse_id.id

            lines.append({
                'partner_id': inv.partner_id.id,
                'partner_name': inv.partner_id.name,
                'warehouse_id': wh_id,
                'warehouse_name': inv.partner_id.warehouse_id.name,
                'invoice_number': inv.number,
                'invoice_date': inv.date_invoice.strftime('%d/%m/%Y'),
                'invoice_amount_total': amount_total,
                'invoice_amount_untaxed': amount_untaxed,
                'invoice_amount_tax': amount_tax,
            })

            # Update warehouse totals
            if wh_id in warehouse_totals:
                warehouse_totals[wh_id]['total'] += amount_total
                warehouse_totals[wh_id]['tax'] += amount_tax
                warehouse_totals[wh_id]['untaxed'] += amount_untaxed

        return {
            'lines': lines,
            'totals': warehouse_totals,
            'date_from': self.date_from.strftime('%Y-%m-%d'),
            'date_to': self.date_to.strftime('%Y-%m-%d'),
            'warehouses': warehouses.ids,
        }

    def action_generate_excel(self):
        """Action to generate the Excel report"""
        self.ensure_one()
        data = self._prepare_report_data()
        return self.env.ref('journal_vente_xlsx.action_sales_journal_xlsx').report_action(self, data=data)