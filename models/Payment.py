"""
Payment module for storing payment and payment detail information.

This module defines two models: Payment and PaymentDetail.
- Payment: Main payment header information
- PaymentDetail: Payment application details linking payments to invoices

Table Name Convention:
    - Main entity uses lowercase singular: "payment"
    - Detail entity uses lowercase plural with 'details' suffix: "paymentdetails"
    - Schema: dbo
    - Follows the established pattern where detail tables use the plural
      root name with 'details' suffix for clarity
"""

from sqlalchemy import (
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


class Payment(Base):
    """
    Represents a payment header record.

    This model stores the primary payment information including payment numbers,
    dates, amounts, methods, and references. It links to the account table to
    associate payments with specific accounts.

    Table Name Convention:
        - Uses lowercase singular form: "payment"
        - Schema: dbo
        - Follows the established pattern of lowercase names for consistency

    Attributes:
        payment_id (int): Primary key, auto-incrementing identifier
        payment_number (str): Unique payment number (max 50 characters)
        account_id (int): Foreign key to account table
        payment_date (date): Date the payment was made
        amount (decimal): Payment amount (money type)
        method (str, optional): Payment method (e.g., 'Credit Card', 'Check', 'Wire')
        reference (str, optional): Reference number or transaction ID
        created_at (datetime): Timestamp of record creation (defaults to current date/time)
    """

    __tablename__ = "payment"
    __table_args__ = {"schema": "dbo"}

    payment_id = Column(Integer, Identity(start=1, increment=1), primary_key=True)
    payment_number = Column(String(50), nullable=False)
    account_id = Column(
        Integer,
        ForeignKey("dbo.account.account_id", name="FK_payment_account_id"),
        nullable=False,
    )
    payment_date = Column(Date, nullable=False)
    amount = Column(MONEY, nullable=False)
    method = Column(String(50))
    reference = Column(String(255))
    created_at = Column(DateTime, nullable=False, server_default=text("GETDATE()"))


class PaymentDetail(Base):
    """
    Represents payment application details linking payments to invoices.

    This model stores how payments are allocated to specific invoices,
    including the amounts applied and allocation dates.

    Table Name Convention:
        - Uses lowercase with 'details' suffix: "paymentdetails"
        - Schema: dbo
        - Follows the established pattern where detail tables use the plural
          root name with 'details' suffix for clarity

    Attributes:
        payment_detail_id (int): Primary key, auto-incrementing identifier
        payment_id (int): Foreign key to payment table
        invoice_id (int): Foreign key to invoice table
        applied_amount (decimal): Amount applied to the invoice (money type)
        allocation_date (date): Date when the payment was applied
        created_at (datetime): Timestamp of record creation (defaults to current date/time)
    """

    __tablename__ = "paymentdetails"
    __table_args__ = {"schema": "dbo"}

    payment_detail_id = Column(
        Integer, Identity(start=1, increment=1), primary_key=True
    )
    payment_id = Column(
        Integer,
        ForeignKey("dbo.payment.payment_id", name="FK_paymentdetails_payment_id"),
        nullable=False,
    )
    invoice_id = Column(
        Integer,
        ForeignKey("dbo.invoice.invoice_id", name="FK_paymentdetails_invoice_id"),
        nullable=False,
    )
    applied_amount = Column(MONEY, nullable=False)
    allocation_date = Column(Date, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=text("GETDATE()"))
