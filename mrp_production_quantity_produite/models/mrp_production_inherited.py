# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api,fields, models
from odoo.addons import decimal_precision as dp
import pdb

class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    #net_quantity=fields.Float('Quantité Produite', digits=dp.get_precision('Product Unit of Measure'),readonly=True,compute='produced_qty',default=0.0,store=True)


    cq_rebuts = fields.Float('Prelevement de CQ', digits=dp.get_precision('Product Unit of Measure'),
                                readonly=True, compute='produced_qty',default=0.0, store=True)

    rejete = fields.Float('Quantité rejetée', digits=dp.get_precision('Product Unit of Measure'),
                                readonly=True,compute='produced_qty' ,default=0.0, store=True)

    val_prod = fields.Float('Validation', digits=dp.get_precision('Product Unit of Measure'),
                                readonly=True,compute='produced_qty' ,default=0.0, store=True)

    rebuts = fields.Float('Rebut Total', digits=dp.get_precision('Product Unit of Measure'),
                                readonly=True, compute='produced_qty',default=0.0, store=True)



    @api.one
    def maj_of(self):
        if self.state=='done':
            self.state='confirmed'
        return True
        
    """
    @api.one
    def cancel(self):
        if self.state=='done':
            for  move in self.move_raw_ids:
                    for quant in move.quant_ids:
                            self._cr.execute("update stock_quant set location_id = " + str(21) +" where id = " + str(quant.id))

            self._cr.execute("update mrp_production set product_qty = 1,  net_quantity=0 where id = " + str(self.id))
            self._cr.execute("delete from stock_quant  where lot_id = " + str(self.lot_id.id))
            self._cr.execute("update stock_production_lot set state = 'draft'  where id = " + str(self.lot_id.id))
            self.state='cancel'
        return True


    """
    @api.one
    @api.depends('scrap_ids')
    def produced_qty(self):
        if self.state=='done':
            self.cq_rebuts = 0.0
            self.rejete = 0.0
            self.val_prod = 0.0
            self.rebuts = 0.0
            cq_qtys = self.scrap_ids.filtered(
                lambda q: q.scrap_location_id.id == 59 and self.product_id == q.product_id)
            rebut_qtys = self.scrap_ids.filtered(
                lambda q: q.scrap_location_id.id == 4 and self.product_id == q.product_id)
            validation_qtys = self.scrap_ids.filtered(
                lambda q: q.scrap_location_id.id == 104 and self.product_id == q.product_id)
            self.cq_rebuts = sum(cq_qtys.mapped('scrap_qty'))
            self.rejete = sum(rebut_qtys.mapped('scrap_qty'))
            self.val_prod = sum(validation_qtys.mapped('scrap_qty'))
            self.rebuts = self.cq_rebuts + self.rejete + self.val_prod
            for line in self.move_raw_ids:
                for lot_move in line.manual_move_line_ids:
                    lot_move.compute_level(self.product_id,self.lot_id,self.campaign_id,self.qty_produced,
                                           self.cq_rebuts,(self.rejete+self.val_prod ))
        return True




    @api.one
    def actualiser_qtys(self):
        mrp_production_obj = self.env['mrp.production']
        OFs=mrp_production_obj.search([('state', '=', 'done'),('date_finished','>','2022-01-01 05:00:00')])
        for OF in OFs:
            OF.produced_qty()
        return True


class inherit_lot_move_line(models.Model):
    _inherit = 'stock.move.line'

    lot_pfpso_id = fields.Many2one('stock.production.lot', string='LOT PF/PSO', store=True, compute='compute_level2')
    product_pfpso_id = fields.Many2one('product.product', string='Article PF/PSO', store=True, compute='compute_level2')
    compagne_id = fields.Many2one('mrp.campaign', string='Campagne', store=True, compute='compute_level2')
    qte_pf_pso = fields.Float(string='Qte PF PSO', store=True, group_operator="avg", compute='compute_level2')
    cq_prm = fields.Float(string='Prv CQ', store=True, group_operator="avg", compute='compute_level2')
    rebut_pf_pso = fields.Float(string='Rebut PF ou PSO', store=True, group_operator="avg", compute='compute_level2')

    @api.one
    def compute_level2(self):
        return True


    @api.one
    def compute_level(self,id0,id1,id2,qty_produced,cq_rebuts,rejete):
        self.product_pfpso_id = id0
        self.lot_pfpso_id = id1
        self.compagne_id = id2
        self.qte_pf_pso = qty_produced
        self.cq_prm = cq_rebuts
        self.rebut_pf_pso = rejete