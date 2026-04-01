Payment Model
================

.. automodule:: models.Payment
   :members:
   :undoc-members:
   :show-inheritance:
   :no-index:

Model Properties
----------------

**Payment Model**
^^^^^^^^^^^^^^^^^

.. py:class:: Payment

   Represents a payment header record.

   This model stores the primary payment information including payment numbers,
   dates, amounts, methods, and references. It links to the account table to
   associate payments with specific accounts.

   Table Name Convention:
       - Uses lowercase singular form: "payment"
       - Schema: dbo
       - Follows the established pattern of lowercase names for consistency

   :ivar payment_id: Primary key, auto-incrementing identifier
   :vartype payment_id: int
   :ivar payment_number: Unique payment number (max 50 characters)
   :vartype payment_number: str
   :ivar account_id: Foreign key to account table
   :vartype account_id: int
   :ivar payment_date: Date the payment was made
   :vartype payment_date: date
   :ivar amount: Payment amount (money type)
   :vartype amount: decimal
   :ivar method: Payment method (e.g., 'Credit Card', 'Check', 'Wire') (optional)
   :vartype method: str
   :ivar reference: Reference number or transaction ID (optional)
   :vartype reference: str
   :ivar created_at: Timestamp of record creation (defaults to current date/time)
   :vartype created_at: datetime

**PaymentDetail Model**
^^^^^^^^^^^^^^^^^^^^^^^

.. py:class:: PaymentDetail

   Represents payment application details linking payments to invoices.

   This model stores how payments are allocated to specific invoices,
   including the amounts applied and allocation dates.

   Table Name Convention:
       - Uses lowercase with 'details' suffix: "paymentdetails"
       - Schema: dbo
       - Follows the established pattern where detail tables use the plural
         root name with 'details' suffix for clarity

   :ivar payment_detail_id: Primary key, auto-incrementing identifier
   :vartype payment_detail_id: int
   :ivar payment_id: Foreign key to payment table
   :vartype payment_id: int
   :ivar invoice_id: Foreign key to invoice table
   :vartype invoice_id: int
   :ivar applied_amount: Amount applied to the invoice (money type)
   :vartype applied_amount: decimal
   :ivar allocation_date: Date when the payment was applied
   :vartype allocation_date: date
   :ivar created_at: Timestamp of record creation (defaults to current date/time)
   :vartype created_at: datetime

Relationships
-------------

- Payment to Account (many-to-one): ``payment.account_id`` -> ``account.account_id`` 
- Payment to PaymentDetail (one-to-many): ``payment.payment_id`` -> ``paymentdetails.payment_id``
- PaymentDetail to Invoice (many-to-one): ``paymentdetails.invoice_id`` -> ``invoice.invoice_id``

Metadata
--------

- Database Schema: dbo
- Primary Key: payment_id (auto-incrementing)
- Foreign Keys:
  - ``payment.account_id`` references ``account.account_id``
  - ``paymentdetails.payment_id`` references ``payment.payment_id``
  - ``paymentdetails.invoice_id`` references ``invoice.invoice_id``
- Default Values:
  - ``created_at`` defaults to current timestamp using SQL Server's GETDATE() function
