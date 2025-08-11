from alembic import op
import sqlalchemy as sa

revision = '0001_initial'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'user',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('telegram_id', sa.String(length=64), nullable=False, unique=True),
        sa.Column('nickname', sa.String(length=255)),
        sa.Column('fyr_balance', sa.Numeric(), server_default='0'),
        sa.Column('last_login', sa.DateTime(timezone=True)),
    )
    op.create_table(
        'asset',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('owner_id', sa.Integer, sa.ForeignKey('user.id'), nullable=False),
        sa.Column('level', sa.Integer, nullable=False, server_default='0'),
        sa.Column('png_path', sa.String(length=255)),
    )


def downgrade():
    op.drop_table('asset')
    op.drop_table('user')
