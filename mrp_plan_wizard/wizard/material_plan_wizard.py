# -*- coding: utf-8 -*-

import logging
from datetime import datetime, timedelta
import pdb

from odoo import models, fields, api
from odoo.addons import decimal_precision as dp
from odoo.tools.float_utils import float_round

_logger = logging.getLogger(__name__)


class stock_location_place(models.Model):
    _inherit = 'stock.location'
    wizard_place=fields.Boolean('Emplacement de Prevision ')

class MaterialPlanWizardLine(models.TransientModel):
    _name = 'mrp.plan.wizard.line'

    product_id = fields.Many2one(
        'product.product',
        string='Product',
        required=True,
        domain=lambda self: [('type_id', '=', 'PF')]
    )
    product_qty = fields.Float(string='Planned Quantity', digits=dp.get_precision('Product Unit of Measure'),
                               required=True)
    product_uom_id = fields.Many2one('uom.uom', 'UoM', required=True)
    qty_available = fields.Float(string='Available', digits=dp.get_precision('Product Unit of Measure'),
                                 compute='_get_product_info', readonly=True)
    qty_forecasted = fields.Float(string='Forecasted', digits=dp.get_precision('Product Unit of Measure'),
                                  compute='_get_product_info', readonly=True)
    stock_uom_id = fields.Many2one('uom.uom', string='UoM', compute='_get_product_info')
    qty_needed = fields.Float(string='Minimum need', digits=dp.get_precision('Product Unit of Measure'),
                              compute='_get_product_info', default=0, readonly=True)
    bom_avail = fields.Boolean(string='BoM', compute='_get_product_info', readonly=True)
    wizard_id = fields.Many2one('mrp.plan.wizard', string='Material Planning Wizard')

    @api.multi
    @api.onchange('product_id', 'product_qty', 'product_uom_id')
    def _get_product_info(self):
        for line in self:
            line.qty_available = line.product_id.qty_available
            line.qty_forecasted = line.product_id.virtual_available

            line.bom_avail = False
            if line.product_id:
                if line.product_id.bom_count > 0:
                    line.bom_avail = True
                line.stock_uom_id = line.product_id.uom_id

            quantity = line.product_qty
            if line.product_uom_id:
                quantity = line.product_uom_id._compute_quantity(
                    line.product_qty,
                    line.stock_uom_id
                )
            diff = quantity - line.qty_available
            if diff < 0:
                diff = 0
            line.qty_needed = diff

    @api.onchange('product_id')
    def onchange_product_id(self):
        self.product_uom_id = self.product_id.uom_id


class MaterialNeedWizardLine(models.TransientModel):
    _name = 'mrp.need.wizard.line'

    product_id = fields.Many2one(
        'product.product',
        string='Product',
        readonly=True,
    )
    product_qty = fields.Float(
        string='Needed Quantity',
        digits=dp.get_precision('Product Unit of Measure'),
        readonly=True
    )
    product_uom_id = fields.Many2one(
        'uom.uom',
        string='UoM',
        readonly=True
    )
    qty_available = fields.Float(
        string='Available',
        digits=dp.get_precision('Product Unit of Measure'),
        compute='_get_product_info',
        readonly=True
    )

    qty_available_alert = fields.Float(
        string='Alert',
        digits=dp.get_precision('Product Unit of Measure'),
        compute='_get_product_info',
        readonly=True
    )
    qty_available_end_life = fields.Float(
        string='Perimé',
        digits=dp.get_precision('Product Unit of Measure'),
        compute='_get_product_info',
        readonly=True
    )
    qty_forecasted = fields.Float(
        string='Forecasted',
        digits=dp.get_precision('Product Unit of Measure'),
        compute='_get_product_info',
        readonly=True
    )
    stock_uom_id = fields.Many2one(
        'uom.uom',
        string='UoM',
        compute='_get_product_info'
    )
    qty_needed = fields.Float(
        string='Minimum Need',
        digits=dp.get_precision('Product Unit of Measure'),
        compute='_get_product_info',
        readonly=True
    )
    bom_avail = fields.Boolean(
        string='BoM',
        compute='_get_product_info',
        readonly=True
    )
    wizard_id = fields.Many2one(
        'mrp.plan.wizard',
        string='Material Planning Wizard'
    )

    @api.multi
    def _get_product_info(self):
        for line in self:

            now = datetime.now()
            now.strftime("%Y-%m-%d %H:%M:%S")

            before30days = datetime.now() + timedelta(days=30)
            before30days.strftime("%Y-%m-%d %H:%M:%S")
            #pdb.set_trace()


            quants=self.env['stock.quant'].search([('product_id.id','=',line.product_id.id),
                                                   ('location_id.wizard_place','=',True)
                                                      ,('life_date','>',before30days)])
            line.qty_available = sum(quants.mapped('quantity'))

            quants=self.env['stock.quant'].search([('product_id.id','=',line.product_id.id),
                                                   ('location_id.wizard_place','=',True),
                                                       ('life_date','>',now),
                                                       ('life_date', '<', before30days)
                                                   ])

            line.qty_available_alert = sum(quants.mapped('quantity'))

            quants=self.env['stock.quant'].search([('product_id.id','=',line.product_id.id),
                                                   ('location_id.wizard_place','=',True)
                                                      ,('life_date','<',now)])

            line.qty_available_end_life = sum(quants.mapped('quantity'))



            line.qty_forecasted = line.product_id.virtual_available

            line.bom_avail = False
            if line.product_id:
                if line.product_id.bom_count > 0:
                    line.bom_avail = True
                line.stock_uom_id = line.product_id.uom_id

            quantity = line.product_qty
            if line.product_uom_id:
                quantity = line.product_uom_id._compute_quantity(
                    line.product_qty,
                    line.stock_uom_id
                )
            diff = quantity - line.qty_available
            if diff < 0:
                diff = 0
            line.qty_needed = diff


class MaterialProductionPlanWizardLine(models.TransientModel):
    _name = 'mrp.production.plan.wizard.line'

    product_id = fields.Many2one(
        'product.product',
        string='Product', readonly=True
    )
    product_qty = fields.Float(
        string='Quantity',
        digits=dp.get_precision('Product Unit of Measure'),
        readonly=True
    )
    product_uom_id = fields.Many2one(
        'uom.uom',
        string='UoM',
        readonly=True
    )
    date_planned = fields.Datetime(
        string='Planned Date',
    )
    bom_id = fields.Many2one(
        'mrp.bom',
        string='BoM',
        domain="['|', ('product_id','=', product_id), '&', ('product_tmpl_id.product_variant_ids','=', product_id), ('product_id','=',False)]"
    )
    wizard_id = fields.Many2one(
        'mrp.plan.wizard',
        string='Material Planning Wizard'
    )


class MaterialPlanWizard(models.TransientModel):
    _name = 'mrp.plan.wizard'

    planning_time = fields.Datetime(
        string='Planned Point',
    )
    orders_created = fields.Boolean(
        string='Production Orders created',
    )

    planned_items = fields.One2many(
        'mrp.plan.wizard.line',
        'wizard_id',
        string='Planned Items',
    )
    needed_items = fields.One2many(
        'mrp.need.wizard.line',
        'wizard_id',
        string='Needed Items',
    )
    mrp_production_items = fields.One2many(
        'mrp.production.plan.wizard.line',
        'wizard_id',
        string='Production Plan Items',
    )

    @api.multi
    def action_load_products(self):
        self.mapped('planned_items').unlink()
        self.mapped('needed_items').unlink()
        product_tmpl_ids = self.env['mrp.bom'].search([]).mapped('product_tmpl_id')
        product_ids = self.env['product.product'].search([
            ('product_tmpl_id', 'in', product_tmpl_ids.ids)
        ])
        self.write({
            'planned_items': [
                (0, 0, {
                    'product_id': product.id,
                    'product_uom_id': product.uom_id.id,
                    'product_qty': 0.0,
                })
                for product in product_ids
            ]
        })
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mrp.plan.wizard',
            'view_type': 'form',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
            'context': self._context,
        }

    @api.multi
    def report_print(self):
        """ Print the invoice and mark it as sent, so that we can see more
            easily the next step of the workflow
        """
        assert len(self) == 1, 'This option should only be used for a single id at a time.'
        if not self.orders_created:
            self.replace_needed_items()
        return self.env.ref('mrp_plan_wizard.plan_purchase_list_test').report_action(
            docids=[obj.id for obj in self]
        )

    @api.multi
    def create_production_orders(self):
        assert len(self) == 1, 'This option should only be used for a single id at a time.'

        for order in self.mrp_production_items:
            vals = {
                'product_id': order.product_id.id,
                'product_qty': order.product_qty,
                'product_uom_id': order.product_uom_id.id,
                'bom_id': order.bom_id and order.bom_id.id or False,
            }
            if order.date_planned:
                vals.update({'date_planned': order.date_planned})

            self.env['mrp.production'].create(vals)

        self.orders_created = True
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mrp.plan.wizard',
            'view_type': 'form',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
            'context': self._context,
        }

    @api.multi
    @api.onchange('planned_items')
    def recompute_planned_items(self):
        if len(self.needed_items) > 0:
            values = self._action_calculate_ingredients()
            self.needed_items = [(6, 0, {})]
            self.mrp_production_items = [(6, 0, {})]
            self.planning_time = values['planning_time']
            self.needed_items = values['needed_items']
            self.mrp_production_items = values['mrp_production_items']

    @api.multi
    def replace_needed_items(self):
        self.write({'needed_items': [(6, 0, {})]})
        self.write({'mrp_production_items': [(6, 0, {})]})
        values = self._action_calculate_ingredients()
        self.write(values)

    @api.multi
    def action_calculate_ingredients(self):
        self.replace_needed_items()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'mrp.plan.wizard',
            'view_type': 'form',
            'view_mode': 'form',
            'res_id': self.id,
            'target': 'new',
            'context': self._context,
        }

    @api.multi
    def _action_calculate_ingredients(self):
        prod_obj = self.env['mrp.production']
        purchase_list = {}
        production_list = {}

        for line in self.planned_items:
            quantity = line.product_qty
            if line.product_uom_id != line.stock_uom_id:
                quantity = line.product_uom_id._compute_quantity(
                    line.product_qty,
                    line.stock_uom_id
                )
            purchase_list, production_list = prod_obj.get_mrp_planned_list(
                line.product_id, quantity, line.stock_uom_id.id,
                purchase_list=purchase_list, production_list=production_list
            )

        digits = self.env['decimal.precision'].precision_get('Product Unit of Measure')

        record_list = []
        for product, qty in purchase_list.items():
            diff = float_round(qty, precision_digits=digits) - product.qty_available
            if diff < 0:
                diff = 0
            _logger.debug(u"%s: %s %s (Lager: %s %s | Einkaufsbedarf: %s %s)", product.name,
                          float_round(qty, precision_digits=digits), product.uom_id.name, product.qty_available,
                          product.uom_id.name, diff, product.uom_id.name)
            record_list.append(
                (0, 0, {
                    'product_id': product.id,
                    'product_uom_id': product.uom_id.id,
                    'product_qty': float_round(qty, precision_digits=digits)
                })
            )
        bom_product_list = []
        for product, qty in production_list.items():
            bom = self.env['mrp.bom'].search([
                '|',
                ('product_tmpl_id', '=', product.product_tmpl_id.id),
                ('product_id', '=', product.id)
            ], limit=1)
            bom_product_list.append(
                (0, 0, {
                    'product_id': product.id,
                    'product_uom_id': product.uom_id.id,
                    'product_qty': float_round(qty, precision_digits=digits),
                    'bom_id': bom and bom.id or False,
                })
            )

        time = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
        return {
            'planning_time': time,
            'needed_items': record_list,
            'mrp_production_items': bom_product_list
        }
