# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb
class inherit_lot_production(models.Model):
     _inherit = 'stock.production.lot'
     maker_id=fields.Many2one('product.maker','Fabricant')
"""
class inherit_lot_move_line(models.Model):
      _inherit = 'stock.move.line'

      lot_pfpso_id = fields.Many2one('stock.production.lot',string='LOT PF/PSO', store=True, compute='_compute_level')
      compagne_id = fields.Many2one('mrp.campaign',string='Campagne', store=True, compute='_compute_level')
      qte_pf_pso = fields.Float(string='Qte PF PSO', store=True ,group_operator="avg", compute='_compute_level')
      cq_prm = fields.Float(string='Prv CQ', store=True, group_operator="avg", compute='_compute_level')
      rebut_pf_pso = fields.Float(string='Rebut PF ou PSO', store=True, group_operator="avg", compute='_compute_level')

      @api.one
      @api.constrains('production_id.qty_produced','production_id.cq_rebuts','production_id.rejete')
      @api.depends('production_id.qty_produced','production_id.cq_rebuts','production_id.rejete')
      def _compute_level(self):
              self.lot_pfpso_id = self.production_id.lot_id
              self.compagne_id = self.production_id.compagne_id
              self.qte_pf_pso = self.production_id.qty_produced
              self.cq_prm = self.production_id.cq_rebuts
              self.rebut_pf_pso = self.production_id.rejete
"""