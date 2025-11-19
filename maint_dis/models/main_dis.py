# -*- coding: utf-8 -*-

from odoo import models, fields, api
import  pdb

class mrp_trs(models.Model):
    _name = 'maint.dis'
    _description = 'Maintenance Disponibilite'
    _order = 'date_int DESC'
    _inherit = ['mail.thread']

    ligne_prod = fields.Many2one('maintenance.ligne',
                             string="Ligne de Répartition",
                             required="True"
                             )


    #group_operator="avg"
    #dt_id = fields.Many2one('maintenance.request', string='N DT', domain="[('maintenance_type','=','corrective'),('stage_id.id','=',3)]")

    active = fields.Boolean(
        string="Calculer la disponibilité",
        default=True,
        help="Calculer la disponibilité",
        compute='_calcule_active'
    )

    company_id = fields.Many2one('res.company',
                              string="Company",
                              default=lambda self: self.env['res.company'].search([('id', '=', 1)])
                             )

    demand_id = fields.Many2one('maintenance.request',
                              string="Demande de maintenance",
                              domain="[('treated','=',False)]",
                             )

    name = fields.Char(string='Numero', default=lambda self: self._get_next_purchasename(), store=True, readonly=True)
    note = fields.Text(string="Note: ",default='\tCompte rendu: \n\n \tProblematique: \n\n\n \tCause: \n\n\n \tAction: ')
    state = fields.Selection([('cancel','Annuler'),('progress', 'Encours'),('done', 'Terminer')], 'State',default='progress')
    type_rapport = fields.Selection([('curative','Curative') ,('preventive', 'Preventive'),
                                     ('reglage', 'Réglage'),('ch', 'Changement de format')
                                     ], string='Type de Rapport', required="True")

    presence_machine = fields.Integer('Temps de Présence (minutes)',default=900,required=True)
    date_int =fields.Date("Date d'intervention",required=True)
    date_debut =fields.Datetime("Date Debut d'intervention",required=True)
    date_fin =fields.Datetime("Date Fin d'intervention ",required=True)

    """	
    duree =fields.Datetime("Durée de cloture",store=True)
    @api.one
    @api.depends('date_debut','date_fin')
    def _duree(self):
    	if self.date_fin and self.date_debut:
        	self.duree = self.date_fin - self.date_debut
        return True
    """
    
    
    
    temps_reparation = fields.Integer("Temps de réparation (minutes)",compute='_temps',readonly=True,store=True)
    temps_fonct = fields.Integer("Temps de Fonctionement (minutes)",compute='_temps',readonly=True,store=True)
    nbr_reparation = fields.Integer("Nombre de réparation",compute='_temps',readonly=True,store=True)
    effect = fields.Selection([('done','Effectuer'),('notdone','Non Effectuer')], required=True, string="Essaye")



    mtbf = fields.Float("MTBF (minutes)",compute='_calcule',readonly=True,store=True)
    mttr = fields.Float("MTTR (minutes)",compute='_calcule',readonly=True,store=True)
    disponibilite = fields.Float("Disponibilité",compute='_calcule',readonly=True,store=True,group_operator='avg')
    #error_ids = fields.Many2one('maint.slect.error')
    error_idsc = fields.One2many('maint.slect.error', 'dis_id')

    maint_idsc = fields.Many2many('maint.inter.type', string="Type d'intervention")

    @api.model
    def _get_next_purchasename(self):
        sequence = self.env['ir.sequence'].search([('code','=','maint_dis')])
        next= sequence.get_next_char(sequence.number_next_actual)
        return next

    @api.model
    def create(self, vals):
        vals['name'] = self.env['ir.sequence'].next_by_code('maint_dis')
        result = super(mrp_trs, self).create(vals)
        return result

    @api.one
    @api.depends('type_rapport')
    def _calcule_active(self):
        if self.type_rapport:
            if self.type_rapport in ('curative','reglage'):
                self.active = True
            else:
                self.active = False

    @api.one
    @api.depends('nbr_reparation','temps_reparation','temps_fonct','active')
    def _calcule(self):
        try:
            self.mtbf = self.temps_fonct / self.nbr_reparation
        except :
            self.mtbf= self.temps_fonct
        try:
            self.mttr = self.temps_reparation / self.nbr_reparation
        except :
            self.mttr = 0.0
        try:
            self.disponibilite = (self.mtbf / (self.mtbf + self.mttr)) * 100.0
        except :
            self.disponibilite = 100.0
        if not self.active:
            self.disponibilite=100.0
            self.mttr=0
            self.mtbf=self.temps_fonct
        return True


    @api.one
    @api.depends('error_idsc','presence_machine')
    def _temps(self):
        i=0
        tmp=0
        for t in self.error_idsc:
            tmp=t.time+tmp
            i=i+1
        self.temps_reparation = tmp
        self.nbr_reparation = i
        self.temps_fonct = self.presence_machine - self.temps_reparation

        return True



    @api.one
    def annuler(self):
        self.state='cancel'
        return True


    @api.one
    def valider(self):
        """
        for error in self.error_idsc:
            for piece in error.piece_ids:
                if piece:
                    self._mvm(piece)
        """
        self.state='done'
        if self.demand_id:
            self.demand_id.treated=True
        return True



    @api.multi
    def _mvm(self, piece):
        stock_move_obj = self.env["stock.move"]
        location_id=self.env['stock.location'].search([('name' ,'=', 'PDR')], limit=1)
        location_dest_id=self.env['stock.location'].search([('id' ,'=', 7)], limit=1)
        vals = {    'orogin': self.name,
                    'product_id': piece.product.id,
                    'product_uom_qty': piece.use_qty,
                    'quantity_done': piece.use_qty,
                    'name': piece.product.name,
                    'product_uom':piece.product.uom_id.id,
                    'location_id': location_id.id,
                    'location_dest_id':location_dest_id.id
           }
        mv = stock_move_obj.create(vals)
        mv.sudo()._action_confirm()
        mv.sudo()._action_done()
        return True

    @api.constrains('presence_machine', 'temps_reparation')
    def _check_time_(self):
        if self.presence_machine < self.temps_reparation:
            raise ValidationError('Erreur: Verifier le temps de travail ')


"""
    @api.one
    def _setName(self):
        sequence = self.env['ir.sequence'].search([('code','=','maint_dis')])
        next= sequence.get_next_char(sequence.number_next_actual)
        self.name=next    
        return True


    @api.model
    def create(self, vals):
        res = super(mrp_trs, self).create(vals)
        res._setName()
        return res
"""




class maint_slect_error(models.Model):
    _inherit = 'maint.slect.error'
    dis_id = fields.Many2one('maint.dis', string= 'Curative',index=True, ondelete='cascade')










