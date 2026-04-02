"""
Purchase Order module for storing purchase order and purchase order detail information.

This module defines two models: PurchaseOrder and PurchaseOrderDetail.
- PurchaseOrder: Main purchase order header information
- PurchaseOrderDetail: Line item details for each purchase order

Table Name Convention:
    - Main entity uses lowercase singular: "purchaseorder"
    - Detail entity uses lowercase plural with 'details' suffix: "purchaseorderdetails"
    - Schema: dbo
    - Follows the established pattern of lowercase names for consistency
"""

from sqlalchemy import (
    DECIMAL,
    Boolean,
    Column,
    Date,
    DateTime,
    ForeignKey,
    Identity,
    Integer,
    String,
    text,
)
from sqlalchemy.dialects.mssql import MONEY

from .base import Base


class PurchaseOrder(Base):
    """
    Represents a purchase order header record.

    This model stores the primary purchase order information including purchase order numbers,
    dates, vendor information, accounting keys, status, and recurrence settings.

    Table Name Convention:
        - Uses lowercase singular form: "purchaseorder"
        - Schema: dbo
        - Follows the established pattern of lowercase names for consistency

    Attributes:
        po_id (int): Primary key, auto-incrementing identifier
        po_number (str): Unique purchase order number (max 50 characters)
        po_date (date): Date the purchase order was created
        vendor_id (int): Identifier for the vendor
        accounting_key_1 (str): First accounting key (e.g., Cost Center / Dept)
        accounting_key_2 (str): Second accounting key (e.g., Object Code / GL Account)
        accounting_key_3 (str): Third accounting key (e.g., Project / Property ID)
        expense_category (str): Expense category for reporting (e.g., 'Utilities')
        status (str): Current status of the purchase order (max 20 characters)
        is_recurring (bool): Flag indicating if this is a recurring PO
        recurrence_end_date (date): End date for recurring PO (NULL if not recurring or indefinite)
        created_at (datetime): Timestamp of record creation (defaults to current date/time)
        updated_at (datetime): Timestamp of last update
    """

    __tablename__ = "purchaseorder"
    __table_args__ = {"schema": "dbo"}

    po_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    po_number = Column(String(50), nullable=False, unique=True)
    po_date = Column(Date, nullable=False)
    vendor_id = Column(Integer, nullable=False)
    accounting_key_1 = Column(String(50), nullable=False)
    accounting_key_2 = Column(String(50), nullable=False)
    accounting_key_3 = Column(String(50), nullable=False)
    expense_category = Column(String(50), nullable=False)
    status = Column(String(20), nullable=False, server_default="Open")
    is_recurring = Column(Boolean, nullable=False, server_default=text("0"))
    recurrence_end_date = Column(Date)
    created_at = Column(DateTime, nullable=False, server_default=text("GETDATE()"))
    updated_at = Column(DateTime)


class PurchaseOrderDetail(Base):
    """
    Represents line item details for a purchase order.

    This model stores the detailed line items that make up each purchase order,
    including descriptions, quantities, unit costs, and account dates for recurring POs.

    Table Name Convention:
        - Uses lowercase with 'details' suffix: "purchaseorderdetails"
        - Schema: dbo
        - Follows the established pattern where detail tables use the plural
          root name with 'details' suffix for clarity

    Attributes:
        detail_id (int): Primary key, auto-incrementing identifier
        po_id (int): Foreign key to purchase order table
        line_number (int): Sequential line number within the purchase order
        description (str): Description of the line item (max 255 characters)
        quantity (decimal): Quantity ordered (decimal 18,4 precision)
        unit_cost (decimal): Cost per unit (decimal 18,6 precision)
        total_cost (decimal): Total cost for this line item (computed as quantity * unit_cost)
        account_start_date (date): Start date for account activity (for recurring POs)
        account_end_date (date): End date for account activity (for recurring POs)
        is_credit_memo (bool): Flag indicating if this line is a credit (negative total)
    """

    __tablename__ = "purchaseorderdetails"
    __table_args__ = {"schema": "dbo"}

    detail_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    po_id = Column(
        Integer,
        ForeignKey("dbo.purchaseorder.po_id", name="FK_purchaseorderdetails_po_id"),
        nullable=False,
    )
    line_number = Column(Integer, nullable=False)
    description = Column(String(255), nullable=False)
    quantity = Column(DECIMAL(18, 4), nullable=False)  # type: ignore
    unit_cost = Column(MONEY, nullable=False)
    total_cost = Column(DECIMAL(18, 6), nullable=False)  # type: ignore
    account_start_date = Column(Date, nullable=False)
    account_end_date = Column(Date)
    is_credit_memo = Column(Boolean, nullable=False, server_default=text("0"))
