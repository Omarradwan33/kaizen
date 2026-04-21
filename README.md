# kaizen

Sales Order Approval Flow

Created a security file and defined a group called Sales Approvers.
Overrode the confirm button method to enforce an approval rule:
If the total amount is ≥ 5000, the system prevents confirmation and displays a warning message.
When this condition is met, the requires_management_approval field is automatically set to True, indicating that approval is required.
Only users assigned to the Sales Approvers group can approve the order.
After approval, the approved_by field is automatically populated with the name of the approving user.
