Invoice Model
================

.. automodule:: models.Invoice
   :members:
   :undoc-members:
   :show-inheritance:
   :no-index:

Model Properties
----------------

**Invoice Model**
^^^^^^^^^^^^^^^^^

.. py:class:: Invoice

   Represents an invoice header record.

   This model stores the primary invoice information including invoice numbers,
   dates, amounts, and status. It links to the account table to associate
   invoices with specific accounts.

   Table Name Convention:
       - Uses lowercase singular form: "invoice"
       - Schema: dbo
       - Follows the established pattern of lowercase names for consistency

   :ivar invoice_id: Primary key, auto-incrementing identifier
   :vartype invoice_id: int
   :ivar invoice_number: Unique invoice number (max 50 characters)
   :vartype invoice_number: str
   :ivar account_id: Foreign key to account table
   :vartype account_id: int
   :ivar issue_date: Date the invoice was issued
   :vartype issue_date: date
   :ivar due_date: Date the invoice is due for payment
   :vartype due_date: date
   :ivar total_amount: Total amount of the invoice (money type)
   :vartype total_amount: decimal
   :ivar status: Current status of the invoice (max 20 characters)
   :vartype status: str
   :ivar created_at: Timestamp of record creation (defaults to current date/time)
   :vartype created_at: datetime

**InvoiceDetail Model**
^^^^^^^^^^^^^^^^^^^^^^^

.. py:class:: InvoiceDetail

   Represents line item details for an invoice.

   This model stores the detailed line items that make up each invoice,
   including descriptions, quantities, unit prices, and line totals.

   Table Name Convention:
       - Uses lowercase with 'details' suffix: "invoicedetails"
       - Schema: dbo
       - Follows the established pattern where detail tables use the plural
         root name with 'details' suffix for clarity

   :ivar invoice_detail_id: Primary key, auto-incrementing identifier
   :vartype invoice_detail_id: int
   :ivar invoice_id: Foreign key to invoice table
   :vartype invoice_id: int
   :ivar line_number: Sequential line number within the invoice
   :vartype line_number: int
   :ivar description: Description of the line item (max 255 characters)
   :vartype description: str
   :ivar quantity: Quantity ordered (decimal 18,2 precision)
   :vartype quantity: decimal
   :ivar unit_price: Price per unit (money type)
   :vartype unit_price: decimal
   :ivar line_total: Total amount for this line item (money type)
   :vartype line_total: decimal
   :ivar created_at: Timestamp of record creation (defaults to current date/time)
   :vartype created_at: datetime

Relationships
-------------

- Invoice to Account (many-to-one): ``invoice.account_id`` -> ``account.account_id`` 
- Invoice to InvoiceDetail (one-to-many): ``invoice.invoice_id`` -> ``invoicedetails.invoice_id``

Metadata
--------

- Database Schema: dbo
- Primary Key: invoice_id (auto-incrementing)
- Foreign Keys:
  - ``invoice.account_id`` references ``account.account_id``
  - ``invoicedetails.invoice_id`` references ``invoice.invoice_id``
- Default Values:
  - ``created_at`` defaults to current timestamp using SQL Server's GETDATE() function
