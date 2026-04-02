# Define models
import json
import logging
from datetime import datetime, timedelta, timezone
from decimal import Decimal

from sqlalchemy import (
    create_engine,
    select,
    text,
)
from sqlalchemy.orm import Session, sessionmaker

import database_config
from models.Account import Account
from models.AccountKey import AccountKey
from models.AccountObject import AccountObject
from models.Invoice import Invoice, InvoiceDetail
from models.Payment import Payment, PaymentDetail
from models.PurchaseOrder import PurchaseOrder, PurchaseOrderDetail
from models.base import Base

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def create_db_engine():
    connection_string = database_config.get_database_url()

    try:
        engine = create_engine(connection_string)
        logger.info("Database engine created successfully, testing connection...")
        with engine.connect() as connection:
            connection.execute(select(1))
        return engine
    except Exception as e:
        logger.error(f"Failed to create database engine: {e}")
        raise


def create_schema():
    engine = create_db_engine()

    Base.metadata.create_all(engine)

    logger.info("Database schema created successfully with SQLAlchemy metadata")


def clear_existing_data(session: Session):
    logger.info("Starting to clear existing data...")

    # Clear data from tables in reverse order to avoid foreign key constraint issues
    session.execute(text("DELETE FROM paymentdetails"))
    session.execute(text("DELETE FROM invoicedetails"))
    session.execute(text("DELETE FROM payment"))
    session.execute(text("DELETE FROM invoice"))
    session.execute(text("DELETE FROM purchaseorderdetails"))
    session.execute(text("DELETE FROM purchaseorder"))
    session.execute(text("DELETE FROM account"))
    session.execute(text("DELETE FROM accountkey"))
    session.execute(text("DELETE FROM accountobject"))
    logger.info("Existing data cleared from all tables")


# Helper function to parse datetime strings into Python datetime objects
def parse_datetime_string(date_string):
    """Parse datetime string from JSON and return Python datetime object."""
    if not date_string:
        return None

    # Handle different datetime formats from the JSON data
    try:
        # Try to parse with timezone information
        if date_string.endswith("Z"):
            # UTC timezone
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        elif "+" in date_string and "T" in date_string:
            # ISO format with timezone
            return datetime.fromisoformat(date_string)
        elif "T" in date_string:
            # ISO format without timezone
            return datetime.fromisoformat(date_string)
        else:
            # Date only
            return datetime.strptime(date_string, "%Y-%m-%d")
    except ValueError:
        logger.warning(f"Could not parse datetime string: {date_string}")
        return None


# Helper function to convert rows to dictionaries with proper datetime parsing
def rows_to_dicts(data):
    if not data or "columns" not in data or "rows" not in data:
        return []
    columns = data["columns"]
    dicts = [dict(zip(columns, row)) for row in data["rows"]]

    # Parse datetime fields in each dictionary
    for d in dicts:
        for key, value in d.items():
            # Convert datetime strings to datetime objects for SQL Server compatibility
            if value is not None:
                if key in (
                    "created_at",
                    "invoice_date",
                    "due_date",
                    "payment_date",
                    "allocation_date",
                ):
                    d[key] = parse_datetime_string(value)

    return dicts


def load_seed_data():
    # Load seed data from JSON file
    with open("seed_data.json") as f:
        seed_data = json.load(f)
    return seed_data


def insert_seed_data(session, seed_data):
    try:
        logger.info("Starting to insert seed data...")

        # Insert account object records first (base lookup table)
        logger.info("Inserting account object records...")
        account_objects = rows_to_dicts(seed_data.get("accountobject"))
        account_object_objects = []
        for obj in account_objects:
            account_object = AccountObject(**obj)
            session.add(account_object)
            account_object_objects.append(account_object)
            logger.info(
                f"Added account object record with ID: {account_object.account_object_id}"
            )

        # Commit account objects to get their IDs
        session.commit()
        logger.info("Account object records committed successfully")

        # Insert account key records (referencing account object)
        logger.info("Inserting account key records...")
        account_keys = rows_to_dicts(seed_data.get("accountkey"))
        account_key_objects = []
        for key in account_keys:
            account_key = AccountKey(**key)
            session.add(account_key)
            account_key_objects.append(account_key)
            logger.info(
                f"Added account key record with ID: {account_key.account_key_id}"
            )

        # Commit account keys to get their IDs
        session.commit()
        logger.info("Account key records committed successfully")

        # Insert account records (referencing account key)
        logger.info("Inserting account records...")
        accounts = rows_to_dicts(seed_data.get("account"))
        for account in accounts:
            # Find the corresponding account key object to get its ID
            account_key_id = account.get("account_key_id")
            if account_key_id:
                # Find the account key object with matching account_key_id
                account_key_obj = next(
                    (
                        ak
                        for ak in account_key_objects
                        if ak.account_key_id == account_key_id
                    ),
                    None,
                )
                if account_key_obj:
                    # Replace the account_key_id with the actual ID from the database
                    logger.info(
                        f"Mapping account_key_id {account_key_id} to database ID {account_key_obj.account_key_id}"
                    )
                    account["account_key_id"] = account_key_obj.account_key_id
                else:
                    logger.warning(
                        f"Account key ID {account_key_id} not found in inserted keys"
                    )
                    continue

            acc = Account(**account)
            session.add(acc)
            logger.info(f"Added account record with ID: {acc.account_id}")

        # Commit all data
        session.commit()
        logger.info("Seed data insertion completed")

        # Insert purchase order records
        logger.info("Inserting purchase order records...")
        purchase_orders = rows_to_dicts(seed_data.get("purchaseorder"))
        if purchase_orders:
            for po in purchase_orders:
                # Remove po_id from the data if it exists to avoid primary key conflicts
                po_data = po.copy()
                po_data.pop("po_id", None)
                purchase_order = PurchaseOrder(**po_data)
                session.add(purchase_order)
                logger.info(
                    f"Added purchase order record with ID: {purchase_order.po_id}"
                )

            # Commit purchase orders to get their IDs
            session.commit()
            logger.info("Purchase order records committed successfully")

            # Insert purchase order details
            logger.info("Inserting purchase order detail records...")
            purchase_order_details = rows_to_dicts(
                seed_data.get("purchaseorderdetails")
            )
            if purchase_order_details:
                for detail in purchase_order_details:
                    purchase_order_detail = PurchaseOrderDetail(**detail)
                    session.add(purchase_order_detail)
                    logger.info(
                        f"Added purchase order detail record with ID: {purchase_order_detail.detail_id}"
                    )

                session.commit()
                logger.info("Purchase order detail records committed successfully")
    except Exception as e:
        logger.error(f"Failed to insert seed data: {e}")
        session.rollback()
        raise


def generate_invoices(session):
    try:
        logger.info("Starting to generate invoices...")

        # Get all accounts
        accounts = session.query(Account).all()

        # Generate invoices for each account
        for account in accounts:
            # Create more invoices for each account (5-10 invoices instead of 3)
            num_invoices = 5 + (account.account_id % 6)  # 5-10 invoices per account
            for i in range(num_invoices):
                # Generate a random invoice date within the last year
                invoice_date = datetime.now(timezone.utc) - timedelta(days=i * 30)
                due_date = invoice_date + timedelta(days=30)

                # Create invoice
                invoice = Invoice(
                    account_id=account.account_id,
                    invoice_number=f"INV-{account.account_id:03d}-{i + 1:03d}",
                    issue_date=invoice_date.date(),
                    due_date=due_date.date(),
                    total_amount=Decimal("1000.00") + Decimal(str(i * 100.00)),
                    status="paid",
                )
                session.add(invoice)
                session.flush()  # Get the invoice_id before creating details

                # Create 10-100 invoice details for this invoice
                num_lines = 10 + (i * 5) % 91  # 10-100 lines per invoice
                line_total = Decimal("0")
                for line_num in range(num_lines):
                    # Create realistic line items with varying quantities and prices
                    quantity = 1 + (line_num % 5)  # 1-5 units
                    unit_price = 100.00 + (line_num % 100)  # $100-$199 per unit
                    line_amount = quantity * unit_price
                    line_total += Decimal(str(line_amount))

                    detail = InvoiceDetail(
                        invoice_id=invoice.invoice_id,
                        description=f"Product {line_num + 1} - {account.account_name}",
                        line_number=line_num + 1,
                        quantity=quantity,
                        unit_price=unit_price,
                        line_total=line_amount,
                    )
                    session.add(detail)

                # Update the invoice total amount to match the sum of line items
                invoice.total_amount = line_total

        session.commit()
        logger.info("Invoices generated successfully")
    except Exception as e:
        logger.error(f"Failed to generate invoices: {e}")
        session.rollback()
        raise


def generate_payments(session):
    try:
        logger.info("Starting to generate payments...")

        # Get all invoices
        invoices = session.query(Invoice).all()

        # Generate payments for each invoice
        for i, invoice in enumerate(invoices):
            # Create a payment for the invoice
            payment = Payment(
                account_id=invoice.account_id,
                payment_number=f"PAY-{invoice.account_id:03d}-{i + 1:03d}",
                payment_date=datetime.now(timezone.utc).date(),
                amount=invoice.total_amount,
                method="Credit Card",
                reference=f"PAY-{invoice.invoice_id:03d}",
            )
            session.add(payment)
            session.flush()  # Get the payment_id before creating details

            # Create payment details
            detail = PaymentDetail(
                payment_id=payment.payment_id,
                invoice_id=invoice.invoice_id,
                applied_amount=invoice.total_amount,
                allocation_date=datetime.now(timezone.utc).date(),
            )
            session.add(detail)

        session.commit()
        logger.info("Payments generated successfully")
    except Exception as e:
        logger.error(f"Failed to generate payments: {e}")
        session.rollback()
        raise


def generate_purchase_orders(session):
    try:
        logger.info("Starting to generate purchase orders...")
        # Get vendors (accounts with type 'Vendor')
        vendors = session.query(Account).filter_by(account_type="Vendor").all()
        if not vendors:
            logger.warning(
                "No vendor accounts found. Skipping purchase order generation."
            )
            return
        # Generate purchase orders for each vendor
        for vendor in vendors:
            # Create 3-8 purchase orders per vendor
            num_pos = 3 + (vendor.account_id % 6)  # 3-8 orders per vendor
            for i in range(num_pos):
                # Generate a random PO date within the last year
                po_date = datetime.now(timezone.utc) - timedelta(days=i * 45)
                recurrence_end = po_date + timedelta(days=365)
                # Create purchase order
                purchase_order = PurchaseOrder(
                    po_number=f"PO-{vendor.account_id:03d}-{i + 1:03d}",
                    po_date=po_date.date(),
                    vendor_id=vendor.account_id,
                    accounting_key_1=f"PRP-{100 + vendor.account_id}",
                    accounting_key_2=f"{5000 + (i % 1000)}",
                    accounting_key_3=f"LEASE-{100 + vendor.account_id}",
                    expense_category="Property_Management",
                    status="Open",
                    is_recurring=1 if i % 3 == 0 else 0,
                    recurrence_end_date=recurrence_end.date() if i % 3 == 0 else None,
                )
                session.add(purchase_order)
                session.flush()  # Get the po_id before creating details
                # Create 2-5 purchase order details for this PO
                num_lines = 2 + (i % 4)  # 2-5 lines per PO
                for line_num in range(num_lines):
                    # Create realistic line items
                    quantity = 1.0 + (line_num % 10)  # 1-10 units
                    unit_cost = 500.00 + (line_num * 100.00)  # $500-$1400 per unit
                    start_date = po_date + timedelta(days=30 * line_num)
                    end_date = start_date + timedelta(days=365)

                    # Calculate total_cost as quantity * unit_cost
                    total_cost = quantity * unit_cost

                    detail = PurchaseOrderDetail(
                        po_id=purchase_order.po_id,
                        line_number=line_num + 1,
                        description=f"Service {line_num + 1} for {vendor.account_name}",
                        quantity=quantity,
                        unit_cost=unit_cost,
                        total_cost=total_cost,
                        account_start_date=start_date.date(),
                        account_end_date=end_date.date(),
                        is_credit_memo=0,
                    )
                    session.add(detail)
        session.commit()
        logger.info("Purchase orders generated successfully")
    except Exception as e:
        logger.error(f"Failed to generate purchase orders: {e}")
        session.rollback()
        raise


def main():
    logger.info("Creating database engine...")
    engine = create_db_engine()

    logger.info("Starting database seeding...")

    # Create schema
    logger.info("Creating database schema with SQLAlchemy metadata...")
    create_schema()

    # Create session once
    Session = sessionmaker(bind=engine)
    session = Session()

    try:
        # Clear existing data
        logger.info("Clearing existing data...")
        clear_existing_data(session)
        session.commit()

        # Insert seed data
        logger.info("Inserting seed data...")
        seed_data = load_seed_data()
        insert_seed_data(session, seed_data)

        # Generate invoices
        logger.info("Generating invoices...")
        generate_invoices(session)

        # Generate payments
        logger.info("Generating payments...")
        generate_payments(session)

        logger.info("Database seeding completed successfully")

        # Generate payments
        logger.info("Generating payments...")
        generate_payments(session)

        # Generate purchase orders
        logger.info("Generating purchase orders...")
        generate_purchase_orders(session)
    except Exception as e:
        logger.error(f"Database seeding failed: {e}")
        session.rollback()
        raise
    finally:
        session.close()


if __name__ == "__main__":
    main()
