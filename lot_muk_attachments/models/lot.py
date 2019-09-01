from odoo import api, fields, models
from odoo.addons.muk_utils.tools import file
import base64


class MukDmsFile(models.Model):
    _inherit = "muk_dms.file"

    @api.depends('name')
    def _compute_extension(self):
        for record in self:
            record.extension = file.guess_extension(record.name) or 'pdf'

    url_link = fields.Char(string='URL Link')


class WebsiteAttachment(models.Model):
    _name = "lot.attachment"

    name = fields.Char(string='Description', translate=True)
    file_id = fields.Many2one('ir.attachment', string='File')
    url_link = fields.Char(string='URL Link',
                           compute='_compute_url',
                           store=True)
    lot_id = fields.Many2one('stock.production.lot',
                             string='Lot')
    directory_id = fields.Many2one('muk_dms.directory',
                                   string='Directory', ondelete='set null')
    attachment_group_ids = fields.Many2many('res.groups', string="Access Role")

    def has_access(self):
        if not self.attachment_group_ids:
            return True
        att = self.attachment_group_ids.filtered(
            lambda g: self._uid in g.users.ids)
        return att and True or False

    @api.one
    @api.depends('file_id')
    def _compute_url(self):
        if self and self.file_id:
            self.url_link = "/web/content/?model=ir" \
                            ".attachment&id=%s" \
                            "&filename_field=datas_fname&field" \
                            "=datas&download=true" % (
                                self.file_id.id)

    @api.one
    def action_update(self):
        for order in self:
            directory_obj = self.env['muk_dms.directory']
            file_obj = self.env['muk_dms.file']

            storage = self.env.ref('lot_muk_attachments.directories_storage')
            category = self.env.ref(
                'lot_muk_attachments.analysis_category').id or False
            tags = self.env.ref('lot_muk_attachments.analysis_tag').id or False

            directory = directory_obj.search([('name', '=',
                                               order.lot_id.name)],
                                             limit=1)

            moves = self.total_traceability()
            if moves:
                if not directory:
                    vals = {
                        'url_link': order.url_link,
                        'name': order.lot_id.name,
                        'is_root_directory': 1,
                        'root_storage': storage.id,
                        'category': category,
                        'tags': [(6, 0, [tags])],
                        'extension': 'pdf'

                    }
                    order.directory_id = directory = directory_obj.sudo().create(
                        vals)
                    for move in moves:
                        for lot in move.component_lot:
                            for attach in lot.lot_attachment_ids:
                                files = {
                                    'url_link': attach.url_link,
                                    'directory': directory.id,
                                    'content_binary': attach.url_link,
                                    'content': attach.file_id.db_datas,
                                    'name': attach.name.replace("/", ""),
                                    'extension': 'pdf'

                                }
                                file_obj.sudo().create(files)
                order.directory_id = directory
                files = {
                    'url_link': order.url_link,
                    'directory': directory.id,
                    'content_binary': order.url_link,
                    'content': order.file_id.db_datas,
                    'name': order.name,
                    'extension': 'pdf'

                }
                file_obj.sudo().create(files)

    @api.multi
    def total_traceability(self):
        track_lot_obj = self.env["mrp.track.lot"]
        for lot in self:
            track_lot_lst = track_lot_obj.search(
                [('product_lot', '=', lot.lot_id.id)])
            moves = self.env["stock.move"]

            for track_lot in track_lot_lst:
                for move in track_lot.st_move:
                    moves |= move
            return moves


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    lot_attachment_ids = fields.One2many('lot.attachment',
                                         'lot_id',
                                         string='Lot Attachment')

    def get_attachment(self):
        attachments = self.lot_attachment_ids.filtered(
            lambda a: a.has_access())
        return attachments


class IrAttachment(models.Model):
    _inherit = 'ir.attachment'

    @api.model
    def name_search(self, name, args=None, operator='ilike', limit=100):
        res = super(IrAttachment, self).name_search(name=name, args=args,
                                                    operator=operator,
                                                    limit=limit)
        new_res = []
        context = dict(self._context)
        if context and context.get('lot_id'):
            lot_attachment = self.search(
                [('res_id', '=', context.get('lot_id')),
                 ('res_model', '=', 'stock.production.lot')])
            for lot in lot_attachment:
                new_res += lot.name_get()
            res = new_res
        return res
