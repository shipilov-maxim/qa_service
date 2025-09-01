from alembic import op
import sqlalchemy as sa

revision = '20250901112418'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'questions',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('text', sa.String(2000), nullable=False),
        sa.Column(
            'created_at',
            sa.DateTime(timezone=True),
            server_default=sa.text('(now() at time zone \'utc\')'),
            nullable=False)
    )
    op.create_table(
        'answers', sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('question_id', sa.Integer(), sa.ForeignKey('questions.id', ondelete='CASCADE'),
                  nullable=False, index=True),
        sa.Column('user_id', sa.String(64), nullable=False, index=True),
        sa.Column('text', sa.String(5000), nullable=False),
        sa.Column('created_at', sa.DateTime(timezone=True),
                  server_default=sa.text('(now() at time zone \'utc\')'), nullable=False)
    )
    op.create_index('ix_questions_id', 'questions', ['id'])


def downgrade():
    op.drop_index('ix_questions_id', table_name='questions')
    op.drop_table('answers')
    op.drop_table('questions')
