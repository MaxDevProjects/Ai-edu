from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, JSON, String, Table
from sqlalchemy.orm import relationship

from app.models.base import Base


household_children = Table(
  'household_children',
  Base.metadata,
  Column('household_id', ForeignKey('households.id'), primary_key=True),
  Column('child_id', ForeignKey('children.id'), primary_key=True)
)


class Household(Base):
  __tablename__ = 'households'

  id = Column(String, primary_key=True)
  name = Column(String, nullable=False)
  preferences = Column(JSON, default=dict)
  created_at = Column(DateTime, default=datetime.utcnow)

  children = relationship('Child', secondary=household_children, back_populates='households')
  adventures = relationship('Adventure', back_populates='household')


class Child(Base):
  __tablename__ = 'children'

  id = Column(String, primary_key=True)
  first_name = Column(String, nullable=False)
  cycle = Column(String, nullable=False)
  interests = Column(JSON, default=list)
  avatar_color = Column(String, default='#fbbf24')
  created_at = Column(DateTime, default=datetime.utcnow)

  households = relationship('Household', secondary=household_children, back_populates='children')


class Adventure(Base):
  __tablename__ = 'adventures'

  id = Column(String, primary_key=True)
  household_id = Column(String, ForeignKey('households.id'), nullable=False)
  title = Column(String, nullable=False)
  subject = Column(String, nullable=False)
  theme = Column(String, nullable=False)
  context = Column(JSON, default=dict)
  status = Column(String, default='draft')
  payload = Column(JSON, default=dict)
  created_at = Column(DateTime, default=datetime.utcnow)

  household = relationship('Household', back_populates='adventures')
  sessions = relationship('Session', back_populates='adventure')


class Session(Base):
  __tablename__ = 'sessions'

  id = Column(String, primary_key=True)
  adventure_id = Column(String, ForeignKey('adventures.id'), nullable=False)
  state = Column(JSON, default=dict)
  progression = Column(Integer, default=0)
  created_at = Column(DateTime, default=datetime.utcnow)

  adventure = relationship('Adventure', back_populates='sessions')
