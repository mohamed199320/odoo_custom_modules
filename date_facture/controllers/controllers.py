# -*- coding: utf-8 -*-
from odoo import http

# class DateFacture(http.Controller):
#     @http.route('/date_facture/date_facture/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/date_facture/date_facture/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('date_facture.listing', {
#             'root': '/date_facture/date_facture',
#             'objects': http.request.env['date_facture.date_facture'].search([]),
#         })

#     @http.route('/date_facture/date_facture/objects/<model("date_facture.date_facture"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('date_facture.object', {
#             'object': obj
#         })