# -*- coding:utf-8 -*-

from odoo import models, fields, api, _


class Campaign(models.Model):
    _name = "mrp.campaign"
    _rec_name = "name"

    reference = fields.Char(
        'Reference',
        readonly=True,
        store=True,
        copy=False,
        default="NUMBER /"
    )
    name = fields.Char(
        'Name',
        copy=False,
        required=True
    )
    date_start = fields.Date(
        'Date Start',
        required=True,
        default=fields.date.today()
    )
    date_end = fields.Date(
        'Date End',
        required=True,
        default=fields.date.today()
    )
    calendar = fields.Char(
        "Calendar",
        readonly=True,
        compute='compute_calendar'
    )
    mrp_production_ids = fields.One2many(
        'mrp.production',
        'campaign_id',
        string='Productions',
        readonly=True
    )

    @api.depends('date_start', 'date_end')
    @api.onchange('date_start', 'date_end')
    def compute_calendar(self):
        for campaign in self:
            if campaign.date_start and campaign.date_end:
                week_start = campaign.date_start.strftime("%V")
                week_end = campaign.date_end.strftime("%V")
                if week_end == week_start:
                    campaign.calendar = _('Week %s') % week_end
                else:
                    campaign.calendar = _('From Week %s to %s') % (week_start, week_end)

    @api.model
    def create(self, vals_list):
        vals_list['reference'] = self.env['ir.sequence'].next_by_code('mrp.campaign') or '/'
        return super(Campaign, self).create(vals_list)

    def get_ordered_productions(self):
        return self.env['mrp.production'].search([('campaign_id', 'in', self.ids)], order="create_date asc")
