"""update category table

Revision ID: update_category_table
Create Date: 2025-09-20 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = 'update_category_table'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Add unique and nullable constraints
    with op.batch_alter_table('categories') as batch_op:
        batch_op.alter_column('name',
                            existing_type=sa.String(),
                            nullable=False)
        batch_op.alter_column('slug',
                            existing_type=sa.String(),
                            nullable=False)
        batch_op.create_index('ix_categories_slug', ['slug'], unique=True)

def downgrade():
    with op.batch_alter_table('categories') as batch_op:
        batch_op.drop_index('ix_categories_slug')
        batch_op.alter_column('name',
                            existing_type=sa.String(),
                            nullable=True)
        batch_op.alter_column('slug',
                            existing_type=sa.String(),
                            nullable=True)