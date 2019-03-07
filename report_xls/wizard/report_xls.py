# -*- coding: utf-8 -*-

import base64

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class ReportXLS(models.TransientModel):
    _name = "report.xls"
    _description = "Report xls"

    file_name = fields.Binary('Excel Report', readonly=True, attachment=True)
    data = fields.Binary('File', readonly=True)
    name = fields.Char('Filename', readonly=True)

    @api.model
    def report_action(self, workbook, filename=_("XLS REPORT")):
        if workbook:
            filename = '%s.%s' % (filename, 'xls')
            workbook.save(filename)
            file = open(filename, "rb")
            file_data = file.read()
            out = base64.encodebytes(file_data)
            record = self.env['report.xls'].create({
                'file_name': out,
                'data': out,
                'name': filename
            })
            return {
                'type': 'ir.actions.act_window',
                'res_model': 'report.xls',
                'view_mode': 'form',
                'view_type': 'form',
                'res_id': record.id,
                'target': 'new',
            }
        raise UserError(
            _('There is no XLS File to print !')
        )
