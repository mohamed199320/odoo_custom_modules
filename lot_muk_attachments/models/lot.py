from odoo import api, fields, models
import pdb



class MukDmsFile(models.Model):
    _inherit = "muk_dms.file"

    lot_id = fields.Many2one('stock.production.lot', string='Lot')
    url_link = fields.Char(string='Lot')

    @api.one
    def action_update(self):
        for order in self:
            directory_obj = self.env['muk_dms.directory']
            file_obj = self.env['muk_dms.file']

            storage = self.env.ref('lot_muk_attachments.directories_storage')
            category = self.env.ref(
                'lot_muk_attachments.analysis_category').id or False
            tags = self.env.ref('lot_muk_attachments.analysis_tag').id or False

            moves = self.total_traceability()
            if moves:
                name = order.directory.files.mapped('name')

                for move in moves:
                    for lot in move.component_lot:
                        for attach in lot.file_ids:
                            if attach.name in name:
                                continue
                            new_attach = attach.copy()
                            files = {
                                'directory': order.directory.id,
                                'name': attach.name,
                            }
                            new_attach.sudo().write(files)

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

    file_ids = fields.One2many('muk_dms.file', 'lot_id', string='File')

    def get_attachment(self):
        attachments = self.file_ids.filtered(
            lambda a: a.has_access())
        return attachments
