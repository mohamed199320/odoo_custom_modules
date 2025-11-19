# -*- coding: utf-8 -*-
from odoo import http

# class ScrapeType(http.Controller):
#     @http.route('/scrape_type/scrape_type/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/scrape_type/scrape_type/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('scrape_type.listing', {
#             'root': '/scrape_type/scrape_type',
#             'objects': http.request.env['scrape_type.scrape_type'].search([]),
#         })

#     @http.route('/scrape_type/scrape_type/objects/<model("scrape_type.scrape_type"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('scrape_type.object', {
#             'object': obj
#         })