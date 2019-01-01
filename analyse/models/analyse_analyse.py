from odoo import models, fields, api

STATE_COLOR_SELECTION = [
    ('0', 'NO'),
    ('1', 'OK'),
]


class AnalyseAnalyse(models.Model):
    _name = 'analyse.analyse'
    _inherit = ['portal.mixin', 'mail.thread', 'mail.activity.mixin']
    _description = 'Analyse'
    _rec_name = 'sheet_id'

    sheet_id = fields.Many2one('analyse.sheet', string='Sheet', readonly=True,
                               states={'draft': [('readonly', False)]},
                               copy=False)
    date = fields.Datetime(string='Date', required=True, readonly=True,
                            index=True,
                            states={'draft': [('readonly', False)]},
                            copy=False, default=fields.Datetime.now)
    product_sheet_id = fields.Many2one(related="sheet_id.product_id",
                                       string='Article', readonly=True,
                                       states={
                                           'draft': [('readonly', False)]},
                                       copy=False)
    analyse_folder_id = fields.Many2one('analyse.folder', string='Document',
                                        readonly=True, states={
            'draft': [('readonly', False)]})
    analyse_sheet_item_ids = fields.One2many('analyse.sheet.items2',
                                             'analyse_id', string='Analyses',
                                             states={'progress': [
                                                 ('readonly', False)]},
                                             copy=True, auto_join=True)
    sequence = fields.Char(string='Sequence', readonly=True)
    manufacturing_order_id = fields.Many2one('mrp.production',
                                             string='Manufacturing order',
                                             states={'draft': [
                                                 ('readonly', False)]})
    product_id = fields.Many2one(related="manufacturing_order_id.product_id",
                                 string='Article', store=True)
    lot_id = fields.Many2one(related='manufacturing_order_id.lot_id',
                             string='Lot', store=True)
    lot_life_date = fields.Datetime(
        related='manufacturing_order_id.lot_life_date', string='Life date',
        store=True)
    company_id = fields.Many2one('res.company', string='Company',
                                 change_default=True,
                                 required=True, readonly=True,
                                 default=lambda self: self.env[
                                     'res.company']._company_default_get(
                                     'analyse.analyse'))

    state = fields.Selection([
        ('draft', 'Draft'),
        ('progress', 'In Progress'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')], string='State',
        copy=False, default='draft', track_visibility='onchange')

    @api.multi
    def action_cancel(self):
        return self.write({'state': 'cancel'})

    @api.multi
    def action_confirm(self):
        return self.write({'state': 'progress'})

    @api.multi
    def action_done(self):
        return self.write({'state': 'done'})

    @api.model
    def create(self, vals):
        seq = self.env['ir.sequence'].next_by_code('analyse.analyse') or '/'
        vals['sequence'] = seq
        sheet = super(AnalyseAnalyse, self).create(vals)
        sheet._generate_sheet()
        return sheet

    def _generate_sheet(self):
        obj = self.env['analyse.sheet.items2']
        for analyse in self.sheet_id:
            for sheet in analyse.analyse_sheet_item_ids:
                vals = {
                    'name': sheet.name,
                    'type': sheet.type,
                    'norm_uom_id': sheet.norm_uom_id and sheet.norm_uom_id.id or False,
                    'analyse_id': self.id,
                    'analyse_sheet_item_id': sheet.id
                }
                sheets = obj.create(vals)
        return True


class AnalyseSheetItems2(models.Model):
    _name = 'analyse.sheet.items2'
    _description = 'Analyse sheet items 2'
    _order = 'sequence'

    name = fields.Char('Name')
    type = fields.Selection([
        ('pass_fail', 'Pass Fail'),
        ('measure', 'Measure'),
    ],
        string="Type")
    norm_uom_id = fields.Many2one('uom.uom', string='UoM')
    sequence = fields.Integer(string='Sequence',
                              related='analyse_sheet_item_id.sequence', store=True)
    analyse_sheet_item_id = fields.Many2one('analyse.sheet.items',
                                            string='Sheet')
    tolerance_min = fields.Float(string='Tolerance min',
                                 related='analyse_sheet_item_id.tolerance_min', store=True)
    tolerance_max = fields.Float(string='Tolerance max',
                                 related='analyse_sheet_item_id.tolerance_max', store=True)
    is_conform = fields.Boolean(string='Conform',
                                related='analyse_sheet_item_id.is_conform', store=True)
    is_conform_result = fields.Boolean(string='Conformity')
    result = fields.Float('Result')
    state_color = fields.Selection(STATE_COLOR_SELECTION, 'State Color',
                                   default='0')
    analyse_id = fields.Many2one('analyse.analyse', string='Analyse')
    state = fields.Many2one('res.partner')

    # def change_color(self):
    # color = int(self.state_color) + 1
    # if (color>1): color = 0
    # return self.write({'state_color': str(color)})

    @api.multi
    @api.onchange('result', 'is_conform_result')
    def _result(self):
        for line in self:
            line.state_color = '0'
            if line.type != 'measure':
                if line.is_conform_result == line.is_conform:
                    line.state_color = '1'
            else:
                if line.tolerance_min <= line.result <= line.tolerance_max:
                    line.state_color = '1'
