from odoo import api, fields, models


class stock_line(models.Model):
    _inherit = 'stock.inventory.line'
    first_cmp =fields.Float('Comptage 01: ')
    second_cmp =fields.Float('Comptage 02: ')
    ecart =fields.Float('Ecart: ', compute="_calcule_ecart")

    @api.one
    @api.depends('first_cmp','second_cmp')
    def _calcule_ecart(self):
        self.ecart=self.first_cmp-self.second_cmp

class stock_line(models.Model):
    _inherit = 'stock.inventory'

    @api.one
    def calcule_ecart(self):
        for line in self.line_ids:
            line.product_qty=line.first_cmp


class stock_line(models.Model):
    _inherit = 'stock.inventory.line'
    first_cmp =fields.Float('Comptage 01: ')
    second_cmp =fields.Float('Comptage 02: ')
    ecart =fields.Float('Ecart: ', compute="_calcule_ecart")

    @api.one
    @api.depends('first_cmp','second_cmp')
    def _calcule_ecart(self):
        self.ecart=self.first_cmp-self.second_cmp


class StockInventoryExport(models.Model):
    _name = "stock.inventory.export"

    @api.multi
    def export_inventory_adjustment_csv(self):
        """
        Method to IDS and Redirect to the URL
        :return:
        """
        return {
            'context': self._context,
            'data': {'ids': self._context.get('active_ids')},
            'type': 'ir.actions.report',
            'report_type': 'qweb-csv',
        }
