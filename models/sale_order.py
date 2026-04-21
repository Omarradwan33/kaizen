# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    requires_management_approval = fields.Boolean(
        string='Requires Management Approval',
        compute='_compute_requires_management_approval',
        store=True,
        readonly=True,
        tracking=True,
        help='Checked when the quotation is open, total exceeds $5,000, and no approver is set yet. '
             '(Stored computed so it stays set despite transaction rollback on blocked confirmation.)',
    )
    approved_by = fields.Many2one(
        comodel_name='res.users',
        string='Approved By',
        copy=False,
        tracking=True,
        readonly=True,
    )

    @api.depends('amount_total', 'approved_by', 'state')
    def _compute_requires_management_approval(self):
        for order in self:
            order.requires_management_approval = bool(
                order.state in ('draft', 'sent')
                and order._approval_threshold_exceeded()
                and not order.approved_by
            )

    def _approval_threshold_exceeded(self):
        """Sensitive orders: total strictly exceeds $5,000 (company currency), per task spec."""
        self.ensure_one()
        return self.amount_total > 5000.0

    def _is_user_allowed_to_approve(self):
        """Only members of Sales Approvers may approve (matches button visibility)."""
        return self.env.user.has_group('sale_order_approval.group_sale_approvers')

    def action_confirm(self):
        for order in self:
            if order._approval_threshold_exceeded() and not order.approved_by:
                raise UserError(_(
                    'This order total exceeds $5,000. Please use Approve Order first; '
                    'management approval is required before confirmation.'
                ))
        return super().action_confirm()

    def action_approve_order(self):
        self.ensure_one()
        if not self._is_user_allowed_to_approve():
            raise AccessError(_('Only Sales Approvers can approve this order.'))
        if not self.requires_management_approval:
            raise UserError(_('This order does not require management approval.'))
        if not self._approval_threshold_exceeded():
            raise UserError(_('The order total is no longer above the approval threshold.'))
        self.write({'approved_by': self.env.user.id})
        self.message_post(
            body=_('Management approval granted by %s.') % self.env.user.display_name,
            subtype_xmlid='mail.mt_comment',
        )
        return self.action_confirm()
