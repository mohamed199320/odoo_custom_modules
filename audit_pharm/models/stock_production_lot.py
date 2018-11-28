# -*- coding: utf-8 -*-

from odoo import models, api, _
from lxml import etree


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    @api.multi
    def action_edit(self):
        production_lot = self[0]
        view = self.env.ref('audit_pharm.audit_wizard_form_view')
        res = {
            'name': _("Modification of production lot"),
            'type': 'ir.actions.act_window',
            'res_model': 'audit.wizard',
            'views': [(view.id, 'form')],
            'view_id': view.id,
            'target': 'new',
            'context': {
                'default_production_lot_id': production_lot.id
            }
        }
        return res

    @api.model
    def fields_view_get(self, view_id=None, view_type='form', toolbar=False,
                        submenu=False):
        res = super(StockProductionLot, self).fields_view_get(
            view_id=view_id, view_type=view_type, toolbar=toolbar,
            submenu=submenu
        )

        doc = etree.XML(res['arch'])
        for node in doc.xpath("//form"):
            node.set('edit',
                     str(self._context.get('allow_edit') == True).lower())
        res['arch'] = etree.tostring(doc, encoding='unicode')
        return res
