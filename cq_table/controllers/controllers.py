# -*- coding: utf-8 -*-
from odoo import http

# class CqTable(http.Controller):
#     @http.route('/cq_table/cq_table/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cq_table/cq_table/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('cq_table.listing', {
#             'root': '/cq_table/cq_table',
#             'objects': http.request.env['cq_table.cq_table'].search([]),
#         })

#     @http.route('/cq_table/cq_table/objects/<model("cq_table.cq_table"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cq_table.object', {
#             'object': obj
#         })