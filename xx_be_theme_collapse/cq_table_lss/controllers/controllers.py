# -*- coding: utf-8 -*-
from odoo import http

# class CqTableLss(http.Controller):
#     @http.route('/cq_table_lss/cq_table_lss/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cq_table_lss/cq_table_lss/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('cq_table_lss.listing', {
#             'root': '/cq_table_lss/cq_table_lss',
#             'objects': http.request.env['cq_table_lss.cq_table_lss'].search([]),
#         })

#     @http.route('/cq_table_lss/cq_table_lss/objects/<model("cq_table_lss.cq_table_lss"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cq_table_lss.object', {
#             'object': obj
#         })