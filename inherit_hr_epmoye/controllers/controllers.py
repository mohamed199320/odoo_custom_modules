# -*- coding: utf-8 -*-
from odoo import http

# class InheritHrEpmoye(http.Controller):
#     @http.route('/inherit_hr_epmoye/inherit_hr_epmoye/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/inherit_hr_epmoye/inherit_hr_epmoye/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('inherit_hr_epmoye.listing', {
#             'root': '/inherit_hr_epmoye/inherit_hr_epmoye',
#             'objects': http.request.env['inherit_hr_epmoye.inherit_hr_epmoye'].search([]),
#         })

#     @http.route('/inherit_hr_epmoye/inherit_hr_epmoye/objects/<model("inherit_hr_epmoye.inherit_hr_epmoye"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('inherit_hr_epmoye.object', {
#             'object': obj
#         })