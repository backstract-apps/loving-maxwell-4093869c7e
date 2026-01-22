from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Applications(Base):
    __tablename__ = 'applications'
    application_id = Column(Integer, primary_key=True, autoincrement=True )
    job_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    resume = Column(String, primary_key=False, autoincrement=True )
    status = Column(String, primary_key=False, autoincrement=True )
    applied_at = Column(DateTime, primary_key=False, autoincrement=True )


class Jobs(Base):
    __tablename__ = 'jobs'
    job_id = Column(Integer, primary_key=True, autoincrement=True )
    company_id = Column(Integer, primary_key=False )
    category_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False, autoincrement=True )
    description = Column(Text, primary_key=False, autoincrement=True )
    location = Column(String, primary_key=False, autoincrement=True )
    salary = Column(String, primary_key=False, autoincrement=True )
    job_type = Column(String, primary_key=False, autoincrement=True )
    status = Column(String, primary_key=False, autoincrement=True )
    posted_at = Column(DateTime, primary_key=False, autoincrement=True )


class Companies(Base):
    __tablename__ = 'companies'
    company_id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    company_name = Column(String, primary_key=False, autoincrement=True )
    description = Column(Text, primary_key=False, autoincrement=True )
    location = Column(String, primary_key=False, autoincrement=True )
    website = Column(String, primary_key=False, autoincrement=True )


class Users(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False, autoincrement=True )
    email = Column(String, primary_key=False, autoincrement=True )
    password = Column(String, primary_key=False, autoincrement=True )
    role = Column(String, primary_key=False, autoincrement=True )
    status = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


class Categories(Base):
    __tablename__ = 'categories'
    category_id = Column(Integer, primary_key=True, autoincrement=True )
    category_name = Column(String, primary_key=False, autoincrement=True )


class MaysonRequestLogger(Base):
    __tablename__ = 'mayson_request_logger'
    id = Column(Integer, primary_key=True, autoincrement=True )
    ts_utc = Column(DateTime, primary_key=False, autoincrement=True )
    method = Column(Text, primary_key=False, autoincrement=True )
    path = Column(Text, primary_key=False, autoincrement=True )
    status_code = Column(Integer, primary_key=False )
    duration_ms = Column(Float, primary_key=False, autoincrement=True )
    client_ip = Column(Text, primary_key=False, autoincrement=True )
    user_agent = Column(Text, primary_key=False, autoincrement=True )
    content_length = Column(Integer, primary_key=False )
    query_params = Column(Text, primary_key=False, autoincrement=True )
    style = Column(Text, primary_key=False, autoincrement=True )
    message = Column(Text, primary_key=False, autoincrement=True )


