# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb


class stock_value_quant(models.Model):
    _inherit = 'stock.quant'
    cost_t = fields.Float('Cout', compute="_cost", store=True, digits=(12, 2))

    @api.one
    @api.depends('lot_id.cost_u', 'quantity')
    def _cost(self):
        self.cost_t = self.quantity * self.lot_id.cost_u
        self.lot_id.femplacement()


class stock_value_lot(models.Model):
    _inherit = 'stock.production.lot'
    emp_interne = fields.Text('Emplacement interne', compute="femplacement", store=True)
    cost_t = fields.Float('Cout', compute="_cost", store=True, digits=(12, 2))
    cost_u = fields.Float('Cout Unitaire', digits=(12, 2))

    @api.one
    @api.depends('cost_u', 'product_qty')
    def _cost(self):
        self.cost_t = self.cost_u * (self.product_qty + self.blocked_quantity)

    @api.one
    def femplacement(self):
        emp_interne = ''
        for quant in self.quant_ids:
            if quant.quantity > 0 and quant.location_id.usage == 'internal':
                emp_interne = quant.location_id.name + '   Qte: ' + str(quant.quantity) + '  '+ quant.product_id.uom_id.name +'\n' + emp_interne
        self.emp_interne = emp_interne


class stock_value_picking(models.Model):
    _inherit = 'stock.picking'
    date_debut_val = fields.Datetime('Date debut val')
    date_fin_val = fields.Datetime('Date fin val')
    date_facture_f = fields.Date('Date Facture')
    facture_id_f = fields.Char('N° Facture')

    @api.one
    @api.constrains('state')
    def _valide_price_u(self):
        if self.picking_type_id.id == 3 and self.state == 'done':
            ppp = []
            zzz = []
            dict_list = {}
            for product in self.purchase_id.order_line:
                if product.product_id.id not in zzz:
                    zzz.append(product.product_id.id)
                    ppp.append(product.price_unit * (1 / product.currency_id.rate))
            dict_list = dict(zip(zzz, ppp))
            for move in self.move_ids_without_package:
                for lot in move.move_line_ids:
                    if lot.product_id.tracking in ('lot', 'serial') and lot.lot_id:
                        lot.lot_id.cost_u = dict_list.get(lot.product_id.id, 0)
                        lot.lot_id.femplacement()

    @api.one
    def all_value_lot_all(self):
        pinking_objs = self.env['stock.picking'].search([('picking_type_id.id', '=', 3), ('state', '=', 'done')])
        pinking_objs = pinking_objs.sorted(lambda x: x.name)
        for picking in pinking_objs:
            picking._valide_price_u()

    @api.one
    def all_value_lot(self):
        pinking_objs = self.env['stock.picking'].search([('picking_type_id.id', '=', 3), ('state', '=', 'done'),
                                                         ('date_done', '>', self.date_debut_val),
                                                         ('date_done', '<', self.date_fin_val)])
        pinking_objs = pinking_objs.sorted(lambda x: x.name)
        for picking in pinking_objs:
            picking._valide_price_u()

    @api.one
    def value_lot_one(self):
        self._valide_price_u()


class stock_value_production(models.Model):
    _inherit = 'mrp.production'
    cost_t = fields.Float('Cout', digits=(12, 2))
    cost_u = fields.Float('Cout Unitaire', digits=(12, 2), group_operator="avg")
    date_debut_val = fields.Datetime('Date debut val')
    date_fin_val = fields.Datetime('Date fin val')

    @api.one
    def all_value_lot(self):
        of_objs = self.env['mrp.production'].search(
            [('state', '=', 'done'), ('date_finished', '>', self.date_debut_val),('real_produced_qty', '>=', 1),
             ('date_finished', '<', self.date_fin_val)])
        of_objs = of_objs.sorted(lambda x: x.name)
        for of in of_objs:
            s = 0.0
            for move in of.move_raw_ids:
                for line in move.manual_move_line_ids:
                    s = float(line.lot_id.cost_u) * float(line.cons_total) + s
            of.cost_t = s
            of.cost_u = of.cost_t / float(of.real_produced_qty)
            of.lot_id.cost_u = of.cost_u
            of.lot_id.cost_t = of.cost_t
            of.lot_id.femplacement()

    @api.one
    def all_value_lot_all(self):
        of_objs = self.env['mrp.production'].search([('state', '=', 'done'),('real_produced_qty', '>=', 1)])
        of_objs = of_objs.sorted(lambda x: x.name)
        for of in of_objs:
            s = 0
            for move in of.move_raw_ids:
                for line in move.manual_move_line_ids:
                    s = line.lot_id.cost_u * line.cons_total + s
            of.cost_t = s
            of.cost_u = of.cost_t / of.real_produced_qty
            of.lot_id.cost_u = of.cost_u
            of.lot_id.cost_t = of.cost_t
            of.lot_id.femplacement()

    @api.one
    def all_value_lot_one(self):
        for of in self:
            s = 0
            for move in of.move_raw_ids:
                for line in move.manual_move_line_ids:
                    s = line.lot_id.cost_u * line.cons_total + s
            of.cost_t = s
            of.cost_u = of.cost_t / of.real_produced_qty
            of.lot_id.cost_u = of.cost_u
            of.lot_id.cost_t = of.cost_t
            of.lot_id.femplacement()

    @api.one
    def button_mark_done(self):
        s = 0
        for product in self.move_raw_ids:
            for line in product.manual_move_line_ids:
                s = line.lot_id.cost_u * line.cons_total + s
        self.cost_t = s
        self.cost_u = self.cost_t / self.real_produced_qty
        self.lot_id.cost_u = self.cost_u
        self.lot_id.cost_t = self.cost_t
        self.lot_id.femplacement()
        res = super().button_mark_done()
        return res
