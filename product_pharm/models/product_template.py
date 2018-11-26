# -*- coding: utf-8 -*-

from odoo import fields, models, api, _
from lxml import etree
from odoo.addons import decimal_precision as dp


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    dci = fields.Many2one(
        'product.dci',
        string='D.C.I',
        track_visibility='always',
        copy = False

    )
    pharmaceutical_form = fields.Many2one(
        'pharmaceutical.form',
        string='Pharmaceutical form',
        track_visibility='always',
        copy=False

    )
    maker_ids = fields.Many2many(
        'product.maker',
        string='Maker',
        track_visibility='always',
        copy=False
    )
    type_id = fields.Many2one(
        'product.category.type',
        string='Type',
        related="categ_id.type_id",
        required=True,
        track_visibility='always', track_sequence=1,
    )

    @api.multi
    def action_edit(self):
        product = self[0]
        view = self.env.ref('product_pharm.product_edit_wizard_form_view')
        res = {
            'name': _("Modification of product"),
            'type': 'ir.actions.act_window',
            'res_model': 'product.edit.wizard',
            'views': [(view.id, 'form')],
            'view_id': view.id,
            'target': 'new',
            'context': {
                'default_product_id': product.id
            }
        }
        return res

    @api.model
    def fields_view_get(self, view_id=None, view_type='form', toolbar=False,
                        submenu=False):
        res = super(ProductTemplate, self).fields_view_get(
            view_id=view_id, view_type=view_type, toolbar=toolbar,
            submenu=submenu
        )

        doc = etree.XML(res['arch'])
        for node in doc.xpath("//form"):
            node.set('edit',
                     str(self._context.get('allow_edit') == True).lower())
        res['arch'] = etree.tostring(doc, encoding='unicode')
        return res
