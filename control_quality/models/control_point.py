# -*- coding: utf-8 -*-

from odoo import models, fields, api


class ControlPoint(models.Model):
    _name = 'control.point'
    _inherit = ['portal.mixin', 'mail.thread', 'mail.activity.mixin']
    _rec_name = 'name_id'

    name_id = fields.Many2one('control.point.name', 'Name', required=True)
    product_id = fields.Many2one('product.product', "Article")
    responsible_id = fields.Many2one('res.users', string="Responsible user")
    control_point_measure_ids = fields.One2many('control.point.measure', 'control_point_id', "Norms")
    location_id = fields.Many2one('stock.location',
                                  'location',
                                  default=lambda self: self.env.ref("control_quality.laboratory_location"),
                                  readonly=True)
    date = fields.Date('Date', default=fields.date.today())
    note = fields.Html('Note')
    reference = fields.Char('Reference', readonly=True)

    @api.model
    def create(self, vals):
        seq = self.env['ir.sequence'].next_by_code('control.point') or '/'
        vals['reference'] = seq
        return super(ControlPoint, self).create(vals)


class ControlPointName(models.Model):
    _name = 'control.point.name'
    _rec_name = 'name'

    name = fields.Char('Name', required=True)


class ControlPointMeasure(models.Model):
    _name = 'control.point.measure'
    _description = 'Control point measure'

    name = fields.Char('Name')
    type = fields.Selection([('pass_fail', 'Pass Fail'),
                             ('measure', 'Measure'), ],
                            string="Type",
                            required=True,
                            track_visibility='onchange')
    norm_uom_id = fields.Many2one('uom.uom', "UoM")
    tolerance_min = fields.Float('Tolerance min')
    tolerance_max = fields.Float('Tolerance max')
    is_conform = fields.Boolean(string='Conformity')
    note = fields.Char('Note')
    control_point_id = fields.Many2one('control.point', "Control Point")
    control_quality_id = fields.Many2one('control.quality', "Control quality")
    sequence = fields.Integer(string='Sequence', default=10)
