odoo.define('sales_prevision.planning_action', function (require) {
'use strict';

var ReportClientAction = require('report.client_action');
var core = require('web.core');
var session = require('web.session');
var Context = require('web.Context');
var _t = core._t;
ReportClientAction.include({
    on_click_planning: function () {
        var self = this;
        this._rpc({
            model: 'mrp.plan.wizard',
            method: 'create_planning_wizard',
            args:  [this.context.lines],
        }).done(function(result) {
            if (result != false)
            {
                 var action = {
                    'type': 'ir.actions.act_window',
                    'res_model': 'mrp.plan.wizard',
                    'views': [[false, 'form']],
                    'context': {
                        lines: self.context.lines
                    },
                    'res_id': result,
                    'target': 'new',
                };
                console.log(action);
                return self.do_action(action);
            }
        });
    },
    start: function () {
        this._super.apply(this, arguments);
        this.$buttons.on('click', '.o_report_planning', this.on_click_planning);
        if (this.context.active_model != 'sale.prevision.wizard')
        {
            this.$buttons.find('.o_report_planning').hide()
        }
    },
});
});
