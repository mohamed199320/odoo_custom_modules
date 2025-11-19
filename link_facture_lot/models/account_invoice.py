# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb


class AccountInvoice(models.Model):
    _inherit = 'account.invoice.line'
    lot_ids2 = fields.Many2many(
        comodel_name='stock.move.line',
        relation='move_account_rel',
        column1='account_line_id',
        column2='move_line_id',
        string='Moves'
    )

    @api.model
    def create(self, vals):
        self._added_move()
        return super(AccountInvoice, self).create(vals)

    @api.one
    def _added_move(self):
        order_id = self.env['sale.order'].search([('name', '=', self.invoice_id.origin)],limit=1)
        if not order_id:
            order_id = self.env['account.invoice'].search([('number', '=', self.invoice_id.origin)], limit=1)
            order_id = self.env['sale.order'].search([('name', '=', order_id.origin)], limit=1)
        if order_id:
            if self.invoice_id.type == 'out_invoice':
                bl_ids = order_id.picking_ids.filtered(lambda x: x.location_id.usage == 'internal' and x.state != 'cancel')
                bl_list=[id.id for id in bl_ids]
                invoice_ids = order_id.invoice_ids.filtered(lambda x: x.state != 'cancel' and x.type == 'out_invoice')
                invoice_list = [id.id for id in invoice_ids]
                try:
                    bl = bl_ids[invoice_list.index(self.invoice_id.id)]
                    self.invoice_id.picking_id_1=bl
                    for move in bl.move_ids_without_package:
                        if self.product_id.id == move.product_id.id:
                            lista = []
                            for move_line in move.move_line_ids:
                                lista.append(move_line.id)
                            if lista:
                                self.lot_ids2 = [(6, 0, lista)]
                except:
                    return
            elif self.invoice_id.type == 'out_refund':
                bl_ids = order_id.picking_ids.filtered(lambda x: x.location_id.usage != 'internal' and x.state != 'cancel')
                bl_list=[id.id for id in bl_ids]
                invoice_ids = order_id.invoice_ids.filtered(lambda x: x.state != 'cancel' and x.type == 'out_refund')
                invoice_list = [id.id for id in invoice_ids]
                try:
                    bl = bl_ids[invoice_list.index(self.invoice_id.id)]
                    self.invoice_id.picking_id_1=bl
                    for move in bl.move_ids_without_package:
                        if self.product_id.id == move.product_id.id:
                            lista = []
                            for move_line in move.move_line_ids:
                                lista.append(move_line.id)
                            if lista:
                                self.lot_ids2 = [(6, 0, lista)]
                except:
                    return
        else:
            print()


class link_facture(models.Model):
    _inherit = 'account.invoice'
    date_de_debut = fields.Datetime('Date de debut')
    date_de_fin = fields.Datetime('Date de fin')
    picking_id_1 = fields.Many2one('stock.picking','BL')
    print_new_report = fields.Boolean('imprimer la nouvelle version',default=True)

    @api.multi
    def add_all_lot(self):
        records = self.search([('type', 'in', ('out_invoice', 'out_refund')),
                               ('create_date','>=',self.date_de_debut),
                               ('create_date','<=',self.date_de_fin)])
        for record in records:
            for line in record.invoice_line_ids:
                line._added_move()

    @api.one
    @api.constrains('state')
    def add_one_lot(self):
        for line in self.invoice_line_ids:
            line._added_move()
