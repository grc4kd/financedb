Purchase Order Model
====================

.. automodule:: models.PurchaseOrder
   :members:
   :undoc-members:
   :show-inheritance:
   :no-index:

Model Properties
------------------

**PurchaseOrder Model**
^^^^^^^^^^^^^^^^^^^^^^^

.. py:class:: PurchaseOrder

   Represents a purchase order header record.

   This model stores the primary purchase order information including purchase order numbers,
   dates, vendor information, accounting keys, status, and recurrence settings.

   Table Name Convention:
       - Uses lowercase singular form: "purchaseorder"
       - Schema: dbo
       - Follows the established pattern of lowercase names for consistency

   :ivar po_id: Primary key, auto-incrementing identifier
   :vartype po_id: int
   :ivar po_number: Unique purchase order number (max 50 characters)
   :vartype po_number: str
   :ivar po_date: Date the purchase order was created
   :vartype po_date: date
   :ivar vendor_id: Identifier for the vendor
   :vartype vendor_id: int
   :ivar accounting_key_1: First accounting key (e.g., Cost Center / Dept)
   :vartype accounting_key_1: str
   :ivar accounting_key_2: Second accounting key (e.g., Object Code / GL Account)
   :vartype accounting_key_2: str
   :ivar accounting_key_3: Third accounting key (e.g., Project / Property ID)
   :vartype accounting_key_3: str
   :ivar expense_category: Expense category for reporting (e.g., 'Utilities')
   :vartype expense_category: str
   :ivar status: Current status of the purchase order (max 20 characters)
   :vartype status: str
   :ivar is_recurring: Flag indicating if this is a recurring PO
   :vartype is_recurring: bool
   :ivar recurrence_end_date: End date for recurring PO (NULL if not recurring or indefinite)
   :vartype recurrence_end_date: date
   :ivar created_at: Timestamp of record creation (defaults to current date/time)
   :vartype created_at: datetime
   :ivar updated_at: Timestamp of last update
   :vartype updated_at: datetime

**PurchaseOrderDetail Model**
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. py:class:: PurchaseOrderDetail

   Represents line item details for a purchase order.

   This model stores the detailed line items that make up each purchase order,
   including descriptions, quantities, unit costs, and account dates for recurring POs.

   Table Name Convention:
       - Uses lowercase with 'details' suffix: "purchaseorderdetails"
       - Schema: dbo
       - Follows the established pattern where detail tables use the plural
         root name with 'details' suffix for clarity

   :ivar detail_id: Primary key, auto-incrementing identifier
   :vartype detail_id: int
   :ivar po_id: Foreign key to purchase order table
   :vartype po_id: int
   :ivar line_number: Sequential line number within the purchase order
   :vartype line_number: int
   :ivar description: Description of the line item (max 255 characters)
   :vartype description: str
   :ivar quantity: Quantity ordered (decimal 18,4 precision)
   :vartype quantity: decimal
   :ivar unit_cost: Cost per unit (decimal 18,6 precision)
   :vartype unit_cost: decimal
   :ivar total_cost: Total cost for this line item (computed as quantity * unit_cost)
   :vartype total_cost: decimal
   :ivar account_start_date: Start date for account activity (for recurring POs)
   :vartype account_start_date: date
   :ivar account_end_date: End date for account activity (for recurring POs)
   :vartype account_end_date: date
   :ivar is_credit_memo: Flag indicating if this line is a credit (negative total)
   :vartype is_credit_memo: bool

Relationships
-------------

- PurchaseOrder to PurchaseOrderDetail (one-to-many): ``purchaseorder.po_id`` -> ``purchaseorderdetails.po_id``

Metadata
--------

- Database Schema: dbo
- Primary Key: po_id (auto-incrementing)
- Foreign Keys:
  - ``purchaseorderdetails.po_id`` references ``purchaseorder.po_id``
- Default Values:
  - ``created_at`` defaults to current timestamp using SQL Server's GETDATE() function
