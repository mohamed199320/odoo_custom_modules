# -*- coding: utf-8 -*-

from datetime import datetime

from odoo import fields, models, api, _
from odoo.addons import decimal_precision as dp

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    dci = fields.Many2one(
        'product.dci',
        string='D.C.I',
        track_visibility='always',
        copy=False
    )
    pharmaceutical_form = fields.Many2one(
        'pharmaceutical.form',
        string='Pharmaceutical form',
        track_visibility='always',
        copy=False

    )
    maker_id = fields.Many2one(
        'product.maker',
        string='Maker',
        track_visibility='always',
        copy=False
    )
    type_id = fields.Char(
        string='Type',
        related="categ_id.type_id.name",
        store=True, readonly=True
    )
    discount = fields.Float(
        string='Discount (%)'
    )
    storage_rule_ids = fields.One2many(
        'storage.rules.line',
        'product_tmpl_id',
        string='Storage rules',
        copy=False,
        required=True,
    )
    is_dangerous = fields.Boolean(
        string='Is dangerous',
    )
    technical_description = fields.Char(
        string='Désignation Technical',
    )
    onu_number = fields.Char(
        string='ONU N°',
    )
    is_psychotropic = fields.Boolean(
        string='Is psychotropic',
    )
    is_bonus = fields.Boolean(
        string='Bonus'
    )
    product_code = fields.Char(
        string='Product code',
        index=True
    )
    display_name = fields.Char(
        "Display name",
        compute="compute_display_name",
        index=True
    )
    produced_lot_sequence_id = fields.Many2one(
        'ir.sequence',
        string='Produced Lot sequence'
    )
    can_edit_dangerous = fields.Boolean(
        string='Can edit dangerous',
        compute='_compute_dangerous_access_rights',
        default=lambda self: self.env.user.has_group('product_lot_pharm.quality_assurance_user')
    )
    can_read_dangerous = fields.Boolean(
        string='Can read dangerous',
        compute='_compute_dangerous_access_rights',
        default=lambda self: self.env.user.has_group(
            'product_lot_pharm.quality_assurance_user') or self.env.user.has_group('product_pharm.product_manager')
    )
    is_allowance = fields.Boolean(
        string='Is allowance product',
    )

    def _compute_dangerous_access_rights(self):
        user = self.env.user
        quality_access = 'product_lot_pharm.quality_assurance_user'
        stock_access = 'product_pharm.product_manager'
        for product in self:
            product.can_edit_dangerous = user.has_group(quality_access)
            product.can_read_dangerous = user.has_group(stock_access) or user.has_group(quality_access)

    @api.onchange('categ_id')
    def on_category_change(self):
        if self.categ_id.produced_lot_sequence_id:
            self.produced_lot_sequence_id = self.categ_id.produced_lot_sequence_id

    @api.depends('default_code')
    def compute_display_name(self):
        for product in self:
            if product.default_code:
                display_name = "[{0}] {1}".format(
                    product.default_code,
                    product.name,
                )
                product.display_name = display_name
            else:
                product.display_name = product.name

    @api.constrains('uom_id', 'uom_po_id')
    def _check_uom(self):
        return True

    @api.model
    def create(self, values):
        sequence_id = self.env['product.category'].browse(values['categ_id']).mapped('type_id.sequence_id')
        if sequence_id:
            values['product_code'] = self.env['ir.sequence'].next_by_code(sequence_id.code)
        if not values.get('uom_po_id'):
            values['uom_po_id'] = values.get('uom_id')
        record = super(ProductTemplate, self).create(
            values
        )
        if record.type_id not in ['MG', 'PR']:
            record.update({
                'active': False
            })
            record.mapped('product_variant_id').update({
                'active': False
            })
            # activity_env = self.env['mail.activity']
            # activity_type = self.env.ref("product_pharm.product_activity_type")
            # model = self.env['ir.model'].search([('model', "=", self._name)], limit=1)
            # for user in self.env['res.users'].search([]).filtered(
            #         lambda u: u.has_group('product_pharm.product_quality_manager')):
            #     data = {
            #         'res_id': record.id,
            #         'res_model_id': model.id,
            #         'activity_type_id': activity_type.id,
            #         'summary': _('The product %s was created by %s. Please check this product then enable it')
            #                    % (record.name, self.env.user.name),
            #         'note': _('New product was created'),
            #         'user_id': user.id,
            #         'date_deadline': datetime.today()
            #     }
            #     activity_env.sudo().create(data)
        return record

    def write(self, vals):
        if vals.get('uom_id') and not vals.get('uom_po_id'):
            vals['uom_po_id'] = vals.get('uom_id')
        super(ProductTemplate, self).write(vals)
        if vals.get('active'):
            self.mapped('product_variant_id').update({
                'active': True
            })
