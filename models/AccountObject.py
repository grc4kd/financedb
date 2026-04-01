"""
Account Object module for storing object type definitions.

This module defines the AccountObject model which represents a lookup table
for different types of objects in the financial system. This follows the database
naming convention of using lowercase plural names for table names (e.g., accountobject).
"""

from sqlalchemy import (
    Column,
    DateTime,
    Integer,
    String,
    Text,
    text,
)

from .base import Base


class AccountObject(Base):
    """
    Represents a lookup table for account object types.

    This model stores the different types of objects that can be associated with
    accounts in the system. It serves as a reference table for categorizing
    account-related entities.

    Table Name Convention:
        - Uses lowercase plural form: "accountobject"
        - Schema: dbo
        - Follows the established pattern of lowercase plural names for consistency

    Attributes:
        account_object_id (int): Primary key, auto-incrementing identifier
        object_name (str): Name of the object type (max 255 characters)
        description (str, optional): Detailed description of the object type
        created_at (datetime): Timestamp of record creation (defaults to current date/time)
    """

    __tablename__ = "accountobject"
    __table_args__ = {"schema": "dbo", "extend_existing": True}

    account_object_id = Column(Integer, primary_key=True, autoincrement=True)
    object_name = Column(String(255), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, nullable=False, server_default=text("GETDATE()"))
