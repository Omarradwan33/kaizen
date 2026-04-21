# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    'name': 'Sales Order Management Approval',
    'author': 'Omar Radwan',
    'version': '19.0.1.0.0',
    'category': 'Sales',
    'summary': '',
    'description': """
Sales order approval workflow (task requirements):
- Fields: Requires Management Approval, Approved By (res.users).
- Block confirmation when total exceeds $5,000 until approved; Sales Approvers group and Approve Order button.
- Approval logged on mail.thread chatter.
    """,
    'depends': ['sale'],
    'data': [
        'security/sale_order_approval_security.xml',
        'views/sale_order_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
}
