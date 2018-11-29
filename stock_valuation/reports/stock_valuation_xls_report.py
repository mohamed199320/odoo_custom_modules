# -*- coding: utf-8 -*-
from odoo import models, _


class StockValuationXLS(models.AbstractModel):
    _name = 'report.stock_valuation.stock_valuation_report.xlsx'
    _inherit = 'report.report_xlsx.abstract'

    data_table_header = [_('Category Name'), _('Product Name'), _('Product Barcode'),
                         _('Default Code'), _('Beginning'), _('Receive'), _('Sales'),
                         _('Internal'), _('Adjustment'), _('Ending'),
                         _('Cost'), _('Total Value')]

    summary_data_table_header = [_('Category Name'), _('Total Beginning'), _('Total Received'),
                                 _('Total Sales'), _('Total Internal'),
                                 _('Total Adjustment'), _('Total Ending'), _('Total Value')]

    def generate_xlsx_report(self, workbook, data, valuations):
        import pdb
        pdb.set_trace()
        style = workbook.add_format({"bg_color": "#C0C0C0",
                                    "bold": True,
                                    'border': 1,
                                    'align': 'center',
                                    'valign': 'vcenter'})
        cell_style = workbook.add_format({
                                    'border': 1,
                                    'align': 'center',
                                    'valign': 'vcenter'})

        title_style = workbook.add_format({"bg_color": "#875A7B",
                                           "bold": True,
                                           'border': 1,
                                           'align': 'center',
                                           'valign': 'vcenter'})
        for valuation in valuations:
            for company in valuation.get_all_companies():
                if valuation.has_valuation(company):
                    if valuation.display_only_summary:
                        row = 9
                        total_sums = [0, 0, 0, 0, 0, 0, 0]
                        sheet = self.create_worksheet(valuation, workbook, company, self.summary_data_table_header)
                        for category in (valuation.get_all_categories() if len(valuation.category_ids) == 0 else valuation.category_ids):
                            sums = [0, 0, 0, 0, 0, 0, 0]
                            col = 0
                            for line in valuation.stock_valuation_lines:
                                if line.product_id.categ_id == category:
                                    sums[0] += line.beginning_qty
                                    sums[1] += line.received_qty
                                    sums[2] += line.sale_qty
                                    sums[3] += line.internal_qty
                                    sums[4] += line.adjustment_qty
                                    sums[5] += line.ending_qty
                                    sums[6] += line.total_value
                            sheet.write(row, col, category.name, cell_style)
                            col += 1
                            i = 0
                            for sum in sums:
                                sheet.write(row, col, sum, cell_style)
                                total_sums[i] += sum
                                i += 1
                                col += 1
                            row += 1

                        sheet.write(row, 0, _("Grand Total"), title_style)
                        i = 0
                        while i < len(total_sums):
                            sheet.write(row, i+1, total_sums[i], title_style)
                            i += 1
                        continue
                    sheet = self.create_worksheet(valuation, workbook, company, self.data_table_header)
                    row = 9
                    col = 0
                    for line in valuation.stock_valuation_lines:
                        if line.product_id.company_id == company:
                            sheet.write(row, col, line.product_id.categ_id.name, cell_style)
                            sheet.write(row, col+1, line.product_id.name, cell_style)
                            sheet.write(row, col+2, line.product_id.barcode, cell_style)
                            sheet.write(row, col+3, line.product_id.default_code, cell_style)
                            sheet.write(row, col+4, line.beginning_qty, cell_style)
                            sheet.write(row, col+5, line.received_qty, cell_style)
                            sheet.write(row, col+6, line.sale_qty, cell_style)
                            sheet.write(row, col+7, line.internal_qty, cell_style)
                            sheet.write(row, col+8, line.adjustment_qty, cell_style)
                            sheet.write(row, col+9, line.ending_qty, cell_style)
                            sheet.write(row, col+10, line.cost, cell_style)
                            sheet.write(row, col+11, line.total_value, cell_style)
                            row += 1
                    col = 4
                    sums = [valuation.total_beginning,
                            valuation.total_receive,
                            valuation.total_sale,
                            valuation.total_internal,
                            valuation.total_adjustment,
                            valuation.total_ending,
                            valuation.total_cost,
                            valuation.total_total_value]
                    sheet.write(row, col-1, _("Grand Total"), title_style)
                    while col < len(self.data_table_header):
                        sheet.write(row, col, sums[col - 4], title_style)
                        col += 1

            sheet.set_column(0, 3, 20)
            sheet.set_column(4, 11, 10)

    def create_worksheet(self, valuation, workbook, company, data_table_header):
        sheet = workbook.add_worksheet(company.name)
        style = workbook.add_format({'bold': True,
                                    'align': 'center',
                                    'valign': 'vcenter',
                                    'border': 1})
        head_style = workbook.add_format({'bold': True,
                                          'bg_color': "#C0C0C0",
                                          'align': 'center',
                                          'valign': 'vcenter',
                                          'border': 1})
        sheet.set_row(0, 20)
        sheet.merge_range("A1:L1", company.name, head_style)

        sheet.merge_range("A4:B4", _("Date"), head_style)
        sheet.merge_range("C4:D4", _("Company"), head_style)
        sheet.merge_range("E4:F4", _("Warehouse(s)"), head_style)
        sheet.merge_range("G4:H4", _("Currency"), head_style)
        sheet.merge_range("I4:J4", _("Display"), head_style)

        sheet.merge_range("A5:B5", "{0} To {1}".format(str(valuation.date_from), str(valuation.date_to)), style)
        sheet.merge_range("C5:D5", company.name, style)
        sheet.merge_range("E5:F5", valuation.print_warehouse_names(), style)
        sheet.merge_range("G5:H5", company.currency_id.name, style)
        sheet.merge_range("I5:J5", _("Detail Report"), style)

        col = 0
        for head in data_table_header:
            sheet.write(8, col, head, head_style)
            col += 1
        return sheet