"""
Account Key module for storing account key-value pairs.

This module defines the AccountKey model which represents a flexible key-value
store for additional account attributes. This follows the database naming convention
of using lowercase plural names for table names (e.g., accountkey).
"""

from sqlalchemy import (
    Column,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    text,
)
from .base import Base


class AccountKey(Base):
    """
    Represents a key-value store for additional account attributes.

    This model provides a flexible way to store additional attributes for accounts
    without modifying the schema. It uses a foreign key relationship to accountobject
    to categorize the type of key being stored.

    Table Name Convention:
        - Uses lowercase plural form: "accountkey"
        - Schema: dbo
        - Follows the established pattern of lowercase plural names for consistency

    Attributes:
        account_key_id (int): Primary key, auto-incrementing identifier
        account_object_id (int): Foreign key to accountobject table
        key_name (str): Name of the key (max 100 characters)
        key_value (str): Value associated with the key (max 255 characters)
        description (str, optional): Description of the key-value pair
        created_at (datetime): Timestamp of record creation (defaults to current date/time)
    """

    __tablename__ = "accountkey"
    __table_args__ = {"schema": "dbo", "extend_existing": True}

    account_key_id = Column(Integer, primary_key=True, autoincrement=True)
    account_object_id = Column(
        Integer,
        ForeignKey(
            "dbo.accountobject.account_object_id",
            name="FK_accountkey_account_object_id",
        ),
        nullable=False,
    )
    key_name = Column(String(100), nullable=False)
    key_value = Column(String(255), nullable=False)
    description = Column(Text)
    created_at = Column(DateTime, nullable=False, server_default=text("GETDATE()"))
