from sqlalchemy import Column, Integer, String

from app.common.mixins import Timestamp
from app.core.database import Base


class Interaction(Base, Timestamp):
    __tablename__ = "tb_interactions"

    interaction_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    product_id = Column(Integer)
    interaction_type = Column(String)
