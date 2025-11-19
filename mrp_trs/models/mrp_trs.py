# -*- coding: utf-8 -*-

from odoo import models, fields, api
import  pdb
class mrp_trs(models.Model):
    _name = 'mrp.trs'
    _description = 'LS TRS'
    _order = 'date_prod desc'
    _inherit = ['mail.thread']

    #lot_id = fields.Many2one('stock.production.lot',string='Lot',domain="[('product_id.categ_id.name', 'in', ('PSO','PF'))]")

    state = fields.Selection([('cancel','Annulé'),('progress', 'Encours'),('done', 'Validé')], 'State',default='progress')

    product_id = fields.Many2one('product.product', string='Article')
    #of_id = fields.Many2one('mrp.production',compute='_get_of', store=True,string='N°: OF')

    @api.one
    def annuler(self):
        self.state='cancel'
        return True

    @api.one
    def valider(self):
        self.state='done'
        return True

    @api.one
    def progress(self):
        self.state='progress'
        return True


    #nomenclature_id = fields.Many2one('mrp.bom',related='of_id.bom_id', store=True,string='Nomenclature')
    #gamme_id = fields.Many2one('mrp.routing',related='of_id.routing_id', store=True,string='Gamme')
    center_id = fields.Many2one('maintenance.equipment', store=True,string='Poste de charge')
    uom_id = fields.Many2one('uom.uom',related='product_id.uom_id', store=True)

    nrb_equipe = fields.Integer(string='Nbr equipe',required=True)
    capacite = fields.Float("Cadence (heure)",digits=(5,2),required=True,default=0.0)



    nbr_piece_produite = fields.Float("Quantité Produite",required=True,digits=(5,2))
    nbr_piece_test = fields.Float("Déchets",digits=(5,2))
    nbr_piece_cq = fields.Float("Prelevement CQ",digits=(5,2))
    date_prod =fields.Date('Date de production',required=True)

    error_ids = fields.One2many('mrp.slect.error','trs_id',string='Les arrets'
                                )

    qty_th = fields.Float("Quantité Théorique ",compute='quantity',readonly=True,store=True,digits=(5,2))
    nbr_piece_rejete = fields.Float("Quantité Perdue",compute='quantity',readonly=True,store=True,digits=(5,2))

    @api.one
    @api.depends('capacite','nbr_piece_test','nbr_piece_cq','temps_requis')
    def quantity(self):
        self.nbr_piece_rejete = ( self.nbr_piece_test+ self.nbr_piece_cq)
        self.qty_th=float(self.temps_requis) * (self.capacite/60.0)
        return True


    temps_arret = fields.Integer("Temps d'arrét total (par minute)",compute='temps',readonly=True,store=True)
    temps_fct = fields.Integer('Temps de fonctionnement (par minute):', compute='temps',readonly=True,store=True)
    temps_net = fields.Integer('Temps Net (par minute):', compute='temps',readonly=True,store=True)
    temps_util = fields.Integer('Temps Util (par minute):', compute='temps',readonly=True,store=True)
    temps_ecadence = fields.Integer('Temps écart de cadence  (par minute):', compute='temps',readonly=True,store=True)
    temps_ovt = fields.Integer('Temps Ouverture (par minute):',readonly=True,store=True)
    temps_requis = fields.Integer('Temps Requis (par minute):')

    @api.one
    @api.depends('temps_requis','error_ids')
    def temps(self):
        tmp=0
        for t in self.error_ids:
            tmp=t.time+tmp
        self.temps_arret=tmp
        self.temps_fct = self.temps_requis - tmp
        if self.capacite>0:
            self.temps_ecadence=(((self.capacite/60.0)*self.temps_fct)-self.nbr_piece_produite)/(self.capacite/60.0)
            self.temps_net=self.temps_fct-self.temps_ecadence
            self.temps_util=self.temps_net-(self.nbr_piece_test/(self.capacite/60.0))
        self.temps_ovt=self.nrb_equipe*450
        return True

    disponibility = fields.Float('Disponibilité % :', compute='statistique',store=True, digits=(3,2),group_operator="avg")
    syntetique = fields.Float('Syntétique %', compute='statistique',store=True, digits=(3,2),group_operator="avg")

    @api.one
    @api.depends('temps_fct','temps_requis','qty_th', 'nbr_piece_produite')
    def statistique(self):
        try:
            self.disponibility = float(self.temps_fct) / float(self.temps_requis)
        except ZeroDivisionError as e:
            self.disponibility=0.0

        try:
            self.syntetique = float(self.nbr_piece_produite) / float(self.qty_th)
        except ZeroDivisionError as e:
            self.syntetique = 0.0

        self.disponibility = float(self.disponibility) * 100.0
        self.syntetique = float(self.syntetique) * 100.0
        return True

    @api.one
    @api.constrains('nbr_piece_produite','nbr_piece_test','nbr_piece_cq')
    def _check_quantity_(self):
               if self.nbr_piece_produite < ( self.nbr_piece_test +self.nbr_piece_cq):
                   raise ValidationError("Vérifier la Quantité produite")

    @api.one
    @api.constrains('temps_requis','temps_arret')
    def _check_time_(self):
               if self.temps_requis < self.temps_arret:
                   raise ValidationError("Vérifier le temps requis")

class mrp_slect_error(models.Model):
    _inherit = 'mrp.slect.error'
    trs_id = fields.Many2one('mrp.trs', "Trs",index=True, ondelete='cascade')

    center_id = fields.Many2one('maintenance.equipment',related='trs_id.center_id',store=True,string='Poste de charge')

    #center_id = fields.Many2one('mrp.workcenter',string='Poste de charge')

    date_prod = fields.Date(related='trs_id.date_prod',
                                store=True,string='Date de production')
    #stage_state = fields.Char(related='error_id.name', string='Arret')

