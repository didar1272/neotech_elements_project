"""initial

Revision ID: 90219e08f0fb
Revises: 
Create Date: 2025-09-07 12:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '90219e08f0fb'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # Create chemicals table
    op.create_table('chemicals',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(), nullable=False),
        sa.Column('cas_number', sa.String(), nullable=False),
        sa.Column('quantity', sa.Float(), nullable=False),
        sa.Column('unit', sa.String(), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('updated_at', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('cas_number')
    )
    op.create_index(op.f('ix_chemicals_id'), 'chemicals', ['id'], unique=False)
    op.create_index(op.f('ix_chemicals_name'), 'chemicals', ['name'], unique=False)
    op.create_index(op.f('ix_chemicals_cas_number'), 'chemicals', ['cas_number'], unique=True)
    
    # Create inventory_logs table
    op.create_table('inventory_logs',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('chemical_id', sa.Integer(), nullable=False),
        sa.Column('action_type', sa.String(), nullable=False),  # Simple string column
        sa.Column('quantity', sa.Float(), nullable=False),
        sa.Column('timestamp', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.ForeignKeyConstraint(['chemical_id'], ['chemicals.id'], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_inventory_logs_id'), 'inventory_logs', ['id'], unique=False)


def downgrade():
    # Drop inventory_logs table
    op.drop_index(op.f('ix_inventory_logs_id'), table_name='inventory_logs')
    op.drop_table('inventory_logs')
    
    # Drop chemicals table
    op.drop_index(op.f('ix_chemicals_cas_number'), table_name='chemicals')
    op.drop_index(op.f('ix_chemicals_name'), table_name='chemicals')
    op.drop_index(op.f('ix_chemicals_id'), table_name='chemicals')
    op.drop_table('chemicals')