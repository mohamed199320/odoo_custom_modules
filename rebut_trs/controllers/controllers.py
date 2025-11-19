# -*- coding: utf-8 -*-
from odoo import http

# class RebutTrs(http.Controller):
#     @http.route('/rebut_trs/rebut_trs/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/rebut_trs/rebut_trs/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('rebut_trs.listing', {
#             'root': '/rebut_trs/rebut_trs',
#             'objects': http.request.env['rebut_trs.rebut_trs'].search([]),
#         })

#     @http.route('/rebut_trs/rebut_trs/objects/<model("rebut_trs.rebut_trs"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('rebut_trs.object', {
#             'object': obj
#         })