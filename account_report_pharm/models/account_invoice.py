# -*- coding: utf-8 -*-

from odoo import models


class AccountInvoice(models.Model):
    _inherit = 'account.invoice'

    def get_invoice_lines_sublists(self):
        self.ensure_one()
        max = 12
        lists = []
        sublist = []
        count = 0
        for line in self.invoice_line_ids:
            count += len(line.move_line_ids) if len(line.move_line_ids) > 0 else 1
            if count <= max:
                sublist.append(line)
            else:
                lists.append(sublist[:])
                sublist = [line]
                count = len(line.move_line_ids)
        lists.append(sublist[:])
        return lists
