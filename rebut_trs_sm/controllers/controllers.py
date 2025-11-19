# -*- coding: utf-8 -*-
from odoo import http

# class RebutTrsSm(http.Controller):
#     @http.route('/rebut_trs_sm/rebut_trs_sm/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/rebut_trs_sm/rebut_trs_sm/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('rebut_trs_sm.listing', {
#             'root': '/rebut_trs_sm/rebut_trs_sm',
#             'objects': http.request.env['rebut_trs_sm.rebut_trs_sm'].search([]),
#         })

#     @http.route('/rebut_trs_sm/rebut_trs_sm/objects/<model("rebut_trs_sm.rebut_trs_sm"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('rebut_trs_sm.object', {
#             'object': obj
#         })