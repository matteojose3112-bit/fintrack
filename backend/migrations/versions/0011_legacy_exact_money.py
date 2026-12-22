"""Store legacy finance amounts as exact decimal text with explicit currency.

Historical currency remains NULL; this migration never infers a currency.
"""
from alembic import op
import sqlalchemy as sa

revision = "0011_legacy_exact_money"
down_revision = "0010_reconciliation_matches"
branch_labels = None
depends_on = None


def upgrade():
    # Batch mode safely rebuilds SQLite tables. PostgreSQL uses explicit casts.
    with op.batch_alter_table("transactions") as batch:
        batch.alter_column("amount", existing_type=sa.Float(), type_=sa.Text(), existing_nullable=False, postgresql_using="amount::text")
        batch.add_column(sa.Column("currency", sa.String(3), nullable=True))
    with op.batch_alter_table("budgets") as batch:
        batch.drop_constraint("uq_budget_user_category", type_="unique")
        batch.alter_column("limit", existing_type=sa.Float(), type_=sa.Text(), existing_nullable=False, postgresql_using='"limit"::text')
        batch.add_column(sa.Column("currency", sa.String(3), nullable=True))
        batch.create_unique_constraint("uq_budget_user_category_currency", ["user_id", "category", "currency"])
    with op.batch_alter_table("goals") as batch:
        batch.alter_column("target_amount", existing_type=sa.Float(), type_=sa.Text(), existing_nullable=False, postgresql_using="target_amount::text")
        batch.alter_column("saved_amount", existing_type=sa.Float(), type_=sa.Text(), existing_nullable=False, postgresql_using="saved_amount::text")
        batch.add_column(sa.Column("currency", sa.String(3), nullable=True))


def downgrade():
    # Downgrade necessarily returns to binary floating point and is lossy.
    with op.batch_alter_table("goals") as batch:
        batch.drop_column("currency")
        batch.alter_column("target_amount", existing_type=sa.Text(), type_=sa.Float(), existing_nullable=False, postgresql_using="target_amount::double precision")
        batch.alter_column("saved_amount", existing_type=sa.Text(), type_=sa.Float(), existing_nullable=False, postgresql_using="saved_amount::double precision")
    with op.batch_alter_table("budgets") as batch:
        batch.drop_constraint("uq_budget_user_category_currency", type_="unique")
        batch.drop_column("currency")
        batch.alter_column("limit", existing_type=sa.Text(), type_=sa.Float(), existing_nullable=False, postgresql_using='"limit"::double precision')
        batch.create_unique_constraint("uq_budget_user_category", ["user_id", "category"])
    with op.batch_alter_table("transactions") as batch:
        batch.drop_column("currency")
        batch.alter_column("amount", existing_type=sa.Text(), type_=sa.Float(), existing_nullable=False, postgresql_using="amount::double precision")
