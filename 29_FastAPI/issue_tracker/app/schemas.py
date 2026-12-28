from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional
# creating enum
class IssuePriority(str,Enum):
    LOW="low"
    MEDIUM="medium"
    HIGH="High"

class IssueStatus(str,Enum):
    OPEN="open"
    IN_PROGRESS="in_progress"
    CLOSED="closed"
    
# pydantic validation for creation
class IssueCreate(BaseModel):
    title:str = Field(min_length=3,max_length=100)
    description:str = Field(min_length=5,max_length=1000)
    priority:IssuePriority = IssuePriority.MEDIUM

# update
class IssueUpdate(BaseModel):
    title:Optional[str]=Field(default=None,max_length=100)
    description:Optional[str]=Field(default=None,min_length=5,max_length=1000)
    priority:Optional[IssuePriority]=None
    status:Optional[IssueStatus]=None

#Get
class IssueOutput(BaseModel):
    id:str
    title:str
    description:str
    priority:IssuePriority
    status:IssueStatus
    