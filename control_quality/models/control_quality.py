from odoo import models, fields, api

STATE_COLOR_SELECTION = [
    ('0', 'NO'),
    ('1', 'OK'),
]


class ControlQuality(models.Model):
    _name = 'control.quality'
    _inherit = ['portal.mixin', 'mail.thread', 'mail.activity.mixin']
    _description = 'Quality control'

    name = fields.Char(string='Name', required=True,
                       states={'draft': [('readonly', False)]},
                       copy=False)
    sequence = fields.Char(string='Sequence', readonly=True)
    product_id = fields.Many2one('product.product', string="Article",
                                 states={'draft': [('readonly', False)]},
                                 copy=False, track_visibility='onchange',
                                 required=True
                                 )
    lot_id = fields.Many2one('stock.production.lot', string="Lot",
                             states={'draft': [('readonly', False)]},
                             copy=False, track_visibility='onchange',
                             required=True
                             )

    control_point_id = fields.Many2one('control.point', string="Control point",
                                       states={'draft': [('readonly', False)]},
                                       copy=False, track_visibility='onchange',
                                       required=True
                                       )
    location_id = fields.Many2one('stock.location',
                                  string='Location',
                                  related="control_point_id.location_id",
                                  readonly=True,
                                  store=True)
    note = fields.Html(string='Note')
    control_quality_measure_ids = fields.One2many('control.quality.measure', 'control_quality_id',
                                                  string="Measures",
                                                  states={'draft': [('readonly', False)]},
                                                  copy=False
                                                  )
    source = fields.Char(string='Source',
                         states={'draft': [('readonly', False)]},
                         copy=False, track_visibility='onchange',
                         required=True
                         )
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
        seq = self.env['ir.sequence'].next_by_code('control.quality') or '/'
        vals['sequence'] = seq
        control_quality = super(ControlQuality, self).create(vals)
        control_quality._generate_measure()
        return control_quality

    def _generate_measure(self):
        obj = self.env['control.quality.measure']
        for control_quality in self.control_point_id:
            for measure in control_quality.control_point_measure_ids:
                vals = {
                    'name': measure.name,
                    'type': measure.type,
                    'tolerance_min': measure.tolerance_min,
                    'tolerance_max': measure.tolerance_max,
                    'is_conform': measure.is_conform,
                    'norm_uom_id': measure.norm_uom_id and measure.norm_uom_id.id or False,
                    'control_quality_id': self.id,
                    'control_quality_measure': measure.id
                }
                measures = obj.create(vals)
        return True

    _sql_constraints = [
        ('name_ref_uniq', 'unique (name, product_id)',
         'The combination of name and product must be unique !'),
    ]


class ControlQualityMeasure(models.Model):
    _name = 'control.quality.measure'
    _description = 'Control quality measures'

    name = fields.Char('Name')
    type = fields.Selection([
        ('pass_fail', 'Pass Fail'),
        ('measure', 'Measure'), ],
        string="Type")
    control_quality_id = fields.Many2one('control.quality', "Control Quality")
    norm_uom_id = fields.Many2one('uom.uom', string='UoM')
    control_point_measure_id = fields.Many2one('control.point.measure',
                                               string='Control point measure')
    control_point_id = fields.Many2one('control.point',
                                       string='Control point',
                                       )

    tolerance_min = fields.Float(string='Tolerance min')
    tolerance_max = fields.Float(string='Tolerance max')
    is_conform = fields.Boolean(string='Conform')
    is_conform_result = fields.Boolean(string='Conformity')
    result = fields.Float(string='Result')
    state_color = fields.Selection(STATE_COLOR_SELECTION, 'State Color',
                                   default='0')
    sequence = fields.Integer(string='Sequence',
                              related='control_point_measure_id.sequence', store=True)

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

