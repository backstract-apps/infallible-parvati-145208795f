from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal
from middleware.application_middleware import default_dependency


router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.delete('/settlements/id/')
async def delete_settlements_id(request: Request, query: schemas.DeleteSettlementsIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_settlements_id(request, db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/group_members/')
async def post_group_members(request: Request, raw_data: schemas.PostGroupMembers, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_group_members(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/settlements/')
async def post_settlements(request: Request, raw_data: schemas.PostSettlements, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_settlements(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_users(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(request: Request, query: schemas.DeleteUsersIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_users_id(request, db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/groups/')
async def get_groups(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_groups(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/groups/id/')
async def get_groups_id(request: Request, query: schemas.GetGroupsIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_groups_id(request, db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/group_members/')
async def get_group_members(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_group_members(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/expenses/')
async def get_expenses(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_expenses(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/group_members/group_id/')
async def get_group_members_group_id(request: Request, query: schemas.GetGroupMembersGroupIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_group_members_group_id(request, db, query.group_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/settlements/id/')
async def get_settlements_id(request: Request, query: schemas.GetSettlementsIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_settlements_id(request, db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(request: Request, query: schemas.GetUsersIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_users_id(request, db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(request: Request, raw_data: schemas.PutUsersId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_users_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/expenses/id/')
async def get_expenses_id(request: Request, query: schemas.GetExpensesIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_expenses_id(request, db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/groups/')
async def post_groups(request: Request, raw_data: schemas.PostGroups, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_groups(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/groups/id/')
async def put_groups_id(request: Request, raw_data: schemas.PutGroupsId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_groups_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(request: Request, raw_data: schemas.PostUsers, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_users(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/expenses/')
async def post_expenses(request: Request, raw_data: schemas.PostExpenses, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.post_expenses(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/expenses/id/')
async def put_expenses_id(request: Request, raw_data: schemas.PutExpensesId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_expenses_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/settlements/id/')
async def put_settlements_id(request: Request, raw_data: schemas.PutSettlementsId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_settlements_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/group_members/group_id/')
async def put_group_members_group_id(request: Request, raw_data: schemas.PutGroupMembersGroupId, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.put_group_members_group_id(request, db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/groups/id/')
async def delete_groups_id(request: Request, query: schemas.DeleteGroupsIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_groups_id(request, db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/group_members/group_id/')
async def delete_group_members_group_id(request: Request, query: schemas.DeleteGroupMembersGroupIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_group_members_group_id(request, db, query.group_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/expenses/id/')
async def delete_expenses_id(request: Request, query: schemas.DeleteExpensesIdQueryParams = Depends(), db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.delete_expenses_id(request, db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/settlements/')
async def get_settlements(request: Request, db: Session = Depends(get_db), protected_deps_1: dict = Depends(default_dependency),  ):
    try:
        return await service.get_settlements(request, db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

