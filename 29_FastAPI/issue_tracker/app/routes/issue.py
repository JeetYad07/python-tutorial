import uuid
from fastapi import APIRouter, HTTPException, status
from app.schemas import IssueCreate,IssueUpdate, IssueOutput, IssueStatus, IssuePriority
from app.storage import load_data,save_data

router = APIRouter(prefix="/api/v1/issues",tags=["issues"])

@router.get('/', response_model=list[IssueOutput])
def get_issues():
    """Get all the issues"""
    issues = load_data()
    return issues

# get issues by id
@router.get('/{issue_id}', response_model=IssueOutput)
def get_issue_by_id(issue_id:str):
    """Get issue by ID"""
    for issue in load_data():
        if issue["id"] == issue_id:
            return issue
    raise HTTPException(status_code=404, detail="Issue not found")

# create issue
@router.post('',response_model=IssueOutput, status_code=status.HTTP_201_CREATED)
def create_issue(payload:IssueCreate):
    """
    Create a new issue
    The data is persisted to Issue/storage
    """

    # load the data
    issues=load_data()

    #payload we will make or entity
    issue = {
        "id":str(uuid.uuid4()), #uuid4 -> random id
        "title":payload.title,
        "description":payload.description,
        "priority":payload.priority,
        "status":IssueStatus.OPEN
    }

    issues.append(issue)
    save_data(issues)
    return issue

# update

@router.put('/{issue_id}', response_model=IssueOutput)
def update_issue(issue_id:str, payload:IssueUpdate):
    """Update an existing issue"""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue['id'] == issue_id:
            updated_issue = issue.copy()
            if payload.title is not None:
                updated_issue['title'] = payload.title
            if payload.description is not None:
                updated_issue['description'] = payload.description
            if payload.priority is not None:
                updated_issue['priority'] = payload.priority
            if payload.status is not None:
                updated_issue['status'] = payload.status
            issues[index] = updated_issue
            save_data(issues)
            return updated_issue
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Issue not found")

# delete
@router.delete('/{issue_id}',status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id:str):
    """Delete an issue by ID"""
    issues=load_data()
    for index, issue in enumerate(issues):
        if issue['id'] == issue_id:
            issues.pop(index)
            save_data(issues)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)