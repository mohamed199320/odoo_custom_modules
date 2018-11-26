# -*- coding: utf-8 -*-

from odoo import fields, models, api, _
from lxml import etree
from odoo.addons import decimal_precision as dp


#########################################
#   Other Information for LS Products   #
#########################################


class ProductDci(models.Model):
    _name = 'product.dci'
    _description = 'DCI'

    name = fields.Char(
        'Name', required=True
    )

    _sql_constraints = [
        ('name_uniq', 'unique(name)', u'Name must be unique !')
    ]


class FormGalenique(models.Model):
    _name = 'form.galenique'
    _description = 'Form Galenique'

    name = fields.Char(
        'Name', required=True
    )

    _sql_constraints = [
        ('name_uniq', 'unique(name)',
         u'Name must be unique !')
    ]


class ProductFabriquant(models.Model):
    _name = 'product.fabriquant'
    _description = 'Fabriquant du produit'

    name = fields.Char(
        'Name', required=True
    )

    _sql_constraints = [
        (
            'name_uniq', 'unique(name)',
            u'Name must be unique !'
        )
    ]


class ProductCategoryType(models.Model):
    _name = 'product.category.type'
    _description = 'Type de category du produit'

    name = fields.Char(
        'Name', required=True
    )

    _sql_constraints = [
        ('name_uniq', 'unique(name)', 'Name must be unique !'
         )
    ]


class ProductProduct(models.Model):
    _inherit = 'product.product'

    pph = fields.Float(
        'PPH', help="Prix pharmacien",
        track_visibility='always',
        digits_compute=dp.get_precision('Product Price')
    )
    ppa = fields.Float(
        'PPA', help="Prix publique appliqué",
        track_visibility='always',
        digits_compute=dp.get_precision('Product Price')
    )
    shp = fields.Float(
        'SHP', help="SHP",
        track_visibility='always',
        digits_compute=dp.get_precision('Product Price')
    )
    colisage = fields.Integer(
        'Colisage'
    )

    @api.model
    def create(self, values):
        product = super(ProductProduct, self).create(
            values
        )
        product.update({
            'active': False
        })
        return product


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    dci = fields.Many2one(
        'product.dci', 'DCI', track_visibility='always'
    )
    form_galenique = fields.Many2one(
        'form.galenique', 'Form Galénique', track_visibility='always'
    )
    fabriquant_id = fields.Many2one(
        'product.fabriquant', 'Fabriquant', track_visibility='always'
    )
    type_id = fields.Many2one(
        'product.category.type',
        string='Type',
        related="categ_id.type_id",
        required=True,
        track_visibility='always'
    )

    @api.multi
    def action_edit(self):
        product = self[0]
        view = self.env.ref('lsa_product.product_edit_wizard_form_view')
        res = {
            'name': _("Modification d'article"),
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


class ProductCategory(models.Model):
    _inherit = 'product.category'

    type_id = fields.Many2one(
        'product.category.type',
        string='Type',
        track_visibility='always',
        required=True
    )
