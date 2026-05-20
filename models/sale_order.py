# -*- coding: utf-8 -*-
from odoo import fields, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_confirm(self):
        check=self.env['account.move'].search([('partner_id','=',self.partner_id),('payment_state','!=','paid')]).mapped('amount_residual')
        sum_check=sum(check)
        print("sum_check",sum_check)
        credit_limit = self.partner_id.credit_limit
        if not self.env.user.has_group('base.group_system'):
            if sum_check>credit_limit:
                raise UserError("limit reached")
        return super().action_confirm()