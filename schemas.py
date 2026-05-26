from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Expenses(BaseModel):
    group_id: Optional[Union[int, float]]=None
    payer_id: Optional[Union[int, float]]=None
    amount: Optional[str]=None
    incurred_at_dt: Optional[Any]=None
    split_details_json: Optional[str]=None


class ReadExpenses(BaseModel):
    group_id: Optional[Union[int, float]]=None
    payer_id: Optional[Union[int, float]]=None
    amount: Optional[str]=None
    incurred_at_dt: Optional[Any]=None
    split_details_json: Optional[str]=None
    class Config:
        from_attributes = True


class GroupMembers(BaseModel):
    user_id: Optional[Union[int, float]]=None


class ReadGroupMembers(BaseModel):
    user_id: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Groups(BaseModel):
    creator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadGroups(BaseModel):
    creator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Settlements(BaseModel):
    group_id: Optional[Union[int, float]]=None
    payer_id: Optional[Union[int, float]]=None
    payee_id: Optional[Union[int, float]]=None
    amount: Optional[str]=None
    settled_at_dt: Optional[Any]=None


class ReadSettlements(BaseModel):
    group_id: Optional[Union[int, float]]=None
    payer_id: Optional[Union[int, float]]=None
    payee_id: Optional[Union[int, float]]=None
    amount: Optional[str]=None
    settled_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    preferred_currency: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    preferred_currency: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostGroupMembers(BaseModel):
    group_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostSettlements(BaseModel):
    group_id: Optional[Union[int, float]]=None
    payer_id: Optional[Union[int, float]]=None
    payee_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    settled_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    preferred_currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGroups(BaseModel):
    creator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGroupsId(BaseModel):
    id: Union[int, float] = Field(...)
    creator_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    preferred_currency: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostExpenses(BaseModel):
    group_id: Optional[Union[int, float]]=None
    payer_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    incurred_at_dt: Optional[str]=None
    split_details_json: Optional[str]=None

    class Config:
        from_attributes = True



class PutExpensesId(BaseModel):
    id: Union[int, float] = Field(...)
    group_id: Optional[Union[int, float]]=None
    payer_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    incurred_at_dt: Optional[str]=None
    split_details_json: Optional[str]=None

    class Config:
        from_attributes = True



class PutSettlementsId(BaseModel):
    id: Union[int, float] = Field(...)
    group_id: Optional[Union[int, float]]=None
    payer_id: Optional[Union[int, float]]=None
    payee_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    settled_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGroupMembersGroupId(BaseModel):
    group_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteSettlementsIdQueryParams(BaseModel):
    """Query parameter validation for delete_settlements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGroupsIdQueryParams(BaseModel):
    """Query parameter validation for get_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGroupMembersGroupIdQueryParams(BaseModel):
    """Query parameter validation for get_group_members_group_id"""
    group_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetSettlementsIdQueryParams(BaseModel):
    """Query parameter validation for get_settlements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetExpensesIdQueryParams(BaseModel):
    """Query parameter validation for get_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroupsIdQueryParams(BaseModel):
    """Query parameter validation for delete_groups_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGroupMembersGroupIdQueryParams(BaseModel):
    """Query parameter validation for delete_group_members_group_id"""
    group_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteExpensesIdQueryParams(BaseModel):
    """Query parameter validation for delete_expenses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
