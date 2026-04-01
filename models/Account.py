"""
Account module for storing account information.

This module defines the Account model which represents the main account records
in the financial system. This follows the database naming convention of using
lowercase singular names for table names (e.g., account).
"""

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    text,
)
from .base import Base


class Account(Base):
    """
    Represents a financial account record.

    This model stores the primary account information including account identifiers,
    names, types, and status. It links to the accountkey table for additional
    configurability through key-value pairs.

    Table Name Convention:
        - Uses lowercase singular form: "account"
        - Schema: dbo
        - Follows the established pattern of lowercase names for consistency
          (singular for main entities, plural for relational entities)

    Attributes:
        account_id (int): Primary key, auto-incrementing identifier
        account_key_id (int): Foreign key to accountkey table for additional attributes
        account_number (str): Unique account number (max 50 characters)
        account_name (str): Name of the account (max 255 characters)
        account_type (str): Type classification of the account (max 50 characters)
        status (str): Account status ('A' for Active, other values for inactive states)
        created_at (datetime): Timestamp of record creation (defaults to current date/time)
    """

    __tablename__ = "account"
    __table_args__ = {"schema": "dbo", "extend_existing": True}

    account_id = Column(Integer, primary_key=True, autoincrement=True)
    account_key_id = Column(
        Integer,
        ForeignKey("dbo.accountkey.account_key_id", name="FK_account_account_key_id"),
        nullable=False,
    )
    account_number = Column(String(50), nullable=False)
    account_name = Column(String(255), nullable=False)
    account_type = Column(String(50), nullable=False)
    status = Column(String(1), nullable=False, server_default="A")
    created_at = Column(DateTime, nullable=False, server_default=text("GETDATE()"))
