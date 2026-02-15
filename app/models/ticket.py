import uuid
import enum
from sqlalchemy import Column, String, DateTime, ForeignKey, Enum, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base


class TicketType(str, enum.Enum):
    QUERY = "QUERY"
    RESOLUTION = "RESOLUTION"
    PROBLEM = "PROBLEM"
    BUG_REPORT = "BUG REPORT"


class ResolutionStatus(str, enum.Enum):
    OPEN = "OPEN"
    PENDING = "PENDING"
    RESOLVED = "RESOLVED"
    CLOSED = "CLOSED"


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    ticket_type = Column(Enum(TicketType), nullable=False)
    priority = Column(String, nullable=True)  # Keeping null for now as requested
    raised_by = Column(String, nullable=False)
    raised_at = Column(DateTime(timezone=True), server_default=func.now())
    assigned_to = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    assigned_by = Column(
        UUID(as_uuid=True), default=uuid.UUID("00000000-0000-0000-0000-000000000000")
    )
    resolution_status = Column(Enum(ResolutionStatus), default=ResolutionStatus.OPEN)

    # Relationship
    assignee = relationship("User", foreign_keys=[assigned_to])
