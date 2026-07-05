{
    'name': 'Account Payment Custom Report',
    'version': '16.0.1.0.0',
    'summary': 'Custom PDF Report for Payments with Tier Validation & Bill Details',
    'author': 'DPS',
    'category': 'Accounting',
    'depends': [
        'account', 
        'base_custom_report', 
        'base_custom_report_tier_validation', 
        'payment_bill_detail',
        'account_payment_tier_validation'
    ],
    'data': [
        'views/account_payment_views.xml',
        'report/payment_report.xml',
        'report/payment_template.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
