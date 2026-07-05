from odoo import models

class AccountPayment(models.Model):
    _name = 'account.payment'
    
    # KITA KEMBALIKAN MIXIN-NYA KE SINI AGAR PDF BISA BACA TANDA TANGAN
    _inherit = ['account.payment', 'custom.report.mixin']

    # (Opsional) Jika Mixin butuh ID template:
    def _get_preview_report_xml_id(self):
        return 'account_payment_custom_report.template_payment_custom'
