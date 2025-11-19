# -*- coding: utf-8 -*-
from odoo import http

# class JournalVenteXlsx(http.Controller):
#     @http.route('/journal_vente_xlsx/journal_vente_xlsx/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/journal_vente_xlsx/journal_vente_xlsx/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('journal_vente_xlsx.listing', {
#             'root': '/journal_vente_xlsx/journal_vente_xlsx',
#             'objects': http.request.env['journal_vente_xlsx.journal_vente_xlsx'].search([]),
#         })

#     @http.route('/journal_vente_xlsx/journal_vente_xlsx/objects/<model("journal_vente_xlsx.journal_vente_xlsx"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('journal_vente_xlsx.object', {
#             'object': obj
#         })