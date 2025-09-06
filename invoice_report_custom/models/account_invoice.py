from odoo import models

class AccountMove(models.Model):
    _inherit = 'account.move'

    def print_custom_report(self):
        # Ganti ini dengan report template kamu
        return self.env.ref('account.account_invoices').report_action(self)
