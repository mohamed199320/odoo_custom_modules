# -*- coding: utf-8 -*-
from odoo import models
import xlsxwriter
import io


class SaleJournalExcelReport(models.AbstractModel):
    _name = 'report.sale_journal_excel.sales_journal_xlsx'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, objects):
        # Get report data
        report_data = objects[0]._prepare_report_data()

        # Create worksheet
        sheet = workbook.add_worksheet('Sales Journal')
        sheet.set_landscape()

        # Define formats
        title_format = workbook.add_format({
            'bold': True,
            'font_size': 16,
            'align': 'center',
            'valign': 'vcenter'
        })

        header_format = workbook.add_format({
            'bold': True,
            'border': 1,
            'bg_color': '#F7F7F7',
            'align': 'center',
            'valign': 'vcenter'
        })

        money_format = workbook.add_format({'num_format': '#,##0.00'})
        date_format = workbook.add_format({'num_format': 'dd/mm/yyyy'})

        # Write title
        sheet.merge_range('A1:G1', 'Sales Journal Report', title_format)
        sheet.merge_range('A2:G2',
                          f"From {report_data['date_from']} to {report_data['date_to']}",
                          workbook.add_format({'align': 'center'}))

        # Write headers
        headers = [
            'Invoice Number',
            'Date',
            'Customer',
            'Warehouse',
            'Untaxed Amount',
            'Tax Amount',
            'Total Amount'
        ]

        for col, header in enumerate(headers):
            sheet.write(3, col, header, header_format)

        # Write data rows
        row = 4
        for line in report_data['lines']:
            sheet.write(row, 0, line['invoice_number'])
            sheet.write(row, 1, line['invoice_date'], date_format)
            sheet.write(row, 2, line['partner_name'])
            sheet.write(row, 3, line['warehouse_name'])
            sheet.write(row, 4, line['invoice_amount_untaxed'], money_format)
            sheet.write(row, 5, line['invoice_amount_tax'], money_format)
            sheet.write(row, 6, line['invoice_amount_total'], money_format)
            row += 1

        # Add warehouse totals
        row += 2
        sheet.merge_range(row, 0, row, 6, 'Warehouse Totals', header_format)
        row += 1

        sheet.write(row, 0, 'Warehouse', header_format)
        sheet.write(row, 1, 'Untaxed Total', header_format)
        sheet.write(row, 2, 'Tax Total', header_format)
        sheet.write(row, 3, 'Grand Total', header_format)

        row += 1
        for wh_id, total in report_data['totals'].items():
            sheet.write(row, 0, total['name'])
            sheet.write(row, 1, total['untaxed'], money_format)
            sheet.write(row, 2, total['tax'], money_format)
            sheet.write(row, 3, total['total'], money_format)
            row += 1

        # Set column widths
        sheet.set_column('A:A', 20)  # Invoice Number
        sheet.set_column('B:B', 12)  # Date
        sheet.set_column('C:C', 30)  # Customer
        sheet.set_column('D:D', 20)  # Warehouse
        sheet.set_column('E:G', 15)  # Amount columns

        # Add some summary statistics
        row += 2
        sheet.write(row, 0, 'Report Summary', header_format)
        sheet.merge_range(row, 1, row, 6, '', header_format)
        row += 1

        sheet.write(row, 0, 'Total Invoices:')
        sheet.write(row, 1, len(report_data['lines']))

        row += 1
        sheet.write(row, 0, 'Total Warehouses:')
        sheet.write(row, 1, len(report_data['totals']))