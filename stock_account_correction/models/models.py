# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class StockMove(models.Model):
    _inherit = "stock.move"

    def _create_account_move_line(self, credit_account_id, debit_account_id, journal_id):
        self.ensure_one()
        AccountMove = self.env['account.move']
        quantity = self.env.context.get('forced_quantity', self.product_qty)
        quantity = quantity if self._is_in() else -1 * quantity

        ref = self.picking_id.name
        if self.env.context.get('force_valuation_amount'):
            if self.env.context.get('forced_quantity') == 0:
                ref = 'Revaluation of %s (negative inventory)' % ref
            elif self.env.context.get('forced_quantity') is not None:
                ref = 'Correction of %s (modification of past move)' % ref

        move_lines = self.with_context(forced_ref=ref)._prepare_account_move_line(quantity, abs(self.value),
                                                                                  credit_account_id, debit_account_id)
        if move_lines:
            old_account_move = self.env['account.move'].sudo().search([('ref', '=', ref)])
            date = self._context.get('force_period_date', fields.Date.context_today(self))
            if not old_account_move:
                new_account_move = AccountMove.sudo().create({'journal_id': journal_id,
                                                              'line_ids': move_lines,
                                                              'date': date,
                                                              'ref': ref,
                                                              'stock_move_id': self.id})
                if len(self.picking_id.move_lines.filtered(lambda pick: pick.quantity_done > 0)) == 1:
                    new_account_move.sudo().post_name()
                    new_account_move.sudo().with_context(allow_edit=True).post()

            else:
                old_account_move.sudo().with_context(allow_edit=True).update({'line_ids': move_lines})
                old_account_move.sudo().post_name()
                old_account_move.sudo().with_context(allow_edit=True).post()


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    @api.multi
    def _update_check(self):
        move_ids = set()
        if not self._context.get('allow_edit'):
            for line in self:
                err_msg = _('Move name (id): %s (%s)') % (line.move_id.name, str(line.move_id.id))
                if line.move_id.state != 'draft':
                    raise UserError(_(
                        'You cannot do this modification on a posted journal entry, you can just change some '
                        'non legal fields. You must revert the journal entry to cancel it.\n%s.') % err_msg)
                if line.reconciled and not (line.debit == 0 and line.credit == 0):
                    raise UserError(_(
                        'You cannot do this modification on a reconciled entry. You can just change some '
                        'non legal fields or you must unreconcile first.\n%s.') % err_msg)
                if line.move_id.id not in move_ids:
                    move_ids.add(line.move_id.id)
        self.env['account.move'].browse(list(move_ids))._check_lock_date()
        return True


class AccountMove(models.Model):
    _inherit = 'account.move'

    @api.multi
    def post_name(self):
        invoice = self._context.get('invoice', False)
        for move in self:
            move.line_ids.create_analytic_lines()
            if not move.name or move.name in ['/', '']:
                new_name = False
                journal = move.journal_id

                if invoice and invoice.move_name and invoice.move_name != '/':
                    new_name = invoice.move_name
                else:
                    if journal.sequence_id:
                        sequence = journal.sequence_id
                        if invoice and invoice.type in ['out_refund', 'in_refund'] and journal.refund_sequence:
                            if not journal.refund_sequence_id:
                                raise UserError(_('Please define a sequence for the credit notes'))
                            sequence = journal.refund_sequence_id
                        new_name = sequence.with_context(ir_sequence_date=move.date).next_by_id()
                    else:
                        raise UserError(_('Please define a sequence on the journal.'))

                if new_name:
                    move.name = new_name
