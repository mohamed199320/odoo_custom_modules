# -*- coding: utf-8 -*-
from odoo import http

# class MaintenanceReqInherited(http.Controller):
#     @http.route('/maintenance_req_inherited/maintenance_req_inherited/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/maintenance_req_inherited/maintenance_req_inherited/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('maintenance_req_inherited.listing', {
#             'root': '/maintenance_req_inherited/maintenance_req_inherited',
#             'objects': http.request.env['maintenance_req_inherited.maintenance_req_inherited'].search([]),
#         })

#     @http.route('/maintenance_req_inherited/maintenance_req_inherited/objects/<model("maintenance_req_inherited.maintenance_req_inherited"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('maintenance_req_inherited.object', {
#             'object': obj
#         })