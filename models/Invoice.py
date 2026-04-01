"""
Invoice module for storing invoice and invoice detail information.

This module defines two models: Invoice and InvoiceDetail.
- Invoice: Main invoice header information
- InvoiceDetail: Line item details for each invoice

Table Name Convention:
    - Main entity uses lowercase singular: "invoice"
    - Detail entity uses lowercase plural with 'details' suffix: "invoicedetails"
    - Schema: dbo
    - Follows the established pattern of lowercase names for consistency
"""

from decimal import Decimal
from sqlalchemy import (
    DECIMAL,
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
from sqlalchemy.orm import Mapped, mapped_column
from .base import Base


class Invoice(Base):
    """
    Represents an invoice header record.

    This model stores the primary invoice information including invoice numbers,
    dates, amounts, and status. It links to the account table to associate
    invoices with specific accounts.

    Table Name Convention:
        - Uses lowercase singular form: "invoice"
        - Schema: dbo
        - Follows the established pattern of lowercase names for consistency

    Attributes:
        invoice_id (int): Primary key, auto-incrementing identifier
        invoice_number (str): Unique invoice number (max 50 characters)
        account_id (int): Foreign key to account table
        issue_date (date): Date the invoice was issued
        due_date (date): Date the invoice is due for payment
        total_amount (decimal): Total amount of the invoice (money type)
        status (str): Current status of the invoice (max 20 characters)
        created_at (datetime): Timestamp of record creation (defaults to current date/time)
    """

    __tablename__ = "invoice"
    __table_args__ = {"schema": "dbo"}

    invoice_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    invoice_number = Column(String(50), nullable=False)
    account_id = Column(
        Integer,
        ForeignKey("dbo.account.account_id", name="FK_invoice_account_id"),
        nullable=False,
    )
    issue_date = Column(Date, nullable=False)
    due_date = Column(Date, nullable=False)
    total_amount: Mapped[Decimal] = mapped_column(MONEY, nullable=False)
    status = Column(String(20), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=text("GETDATE()"))


class InvoiceDetail(Base):
    """
    Represents line item details for an invoice.

    This model stores the detailed line items that make up each invoice,
    including descriptions, quantities, unit prices, and line totals.

    Table Name Convention:
        - Uses lowercase with 'details' suffix: "invoicedetails"
        - Schema: dbo
        - Follows the established pattern where detail tables use the plural
          root name with 'details' suffix for clarity

    Attributes:
        invoice_detail_id (int): Primary key, auto-incrementing identifier
        invoice_id (int): Foreign key to invoice table
        line_number (int): Sequential line number within the invoice
        description (str): Description of the line item (max 255 characters)
        quantity (decimal): Quantity ordered (decimal 18,2 precision)
        unit_price (decimal): Price per unit (money type)
        line_total (decimal): Total amount for this line item (money type)
        created_at (datetime): Timestamp of record creation (defaults to current date/time)
    """

    __tablename__ = "invoicedetails"
    __table_args__ = {"schema": "dbo"}

    invoice_detail_id = Column(
        Integer, Identity(start=1, increment=1), primary_key=True
    )
    invoice_id = Column(
        Integer,
        ForeignKey("dbo.invoice.invoice_id", name="FK_invoicedetails_invoice_id"),
        nullable=False,
    )
    line_number = Column(Integer, nullable=False)
    description = Column(String(255), nullable=False)
    quantity = Column(DECIMAL(18, 2), nullable=False)  # type: ignore
    unit_price = Column(MONEY, nullable=False)
    line_total = Column(MONEY, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=text("GETDATE()"))
