"""Initial migration: repository bootstrap for WorkshopBooker."""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "0001_initial"
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    # Add your initial tables here, for example:
    # op.create_table('customers', sa.Column('id', sa.Integer, primary_key=True))
    pass

def downgrade() -> None:
    # Drop initial tables here
    pass
