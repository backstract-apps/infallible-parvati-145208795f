from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from loguru import logger
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse, StreamingResponse
import models, schemas
import boto3
import jwt
from datetime import datetime, timezone, date, time
import requests
import math
import os
import json
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    RunConfig,
    ModelSettings,
    InputGuardrail,
    OutputGuardrail,
)
import agent_session_store as store


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


class SessionStoreAdapter:

    def load_session(self, session_id: str) -> dict:
        return store.load_session_memory(session_id)

    def save_session(self, session_id: str, data: dict) -> None:
        store.save_session_memory(session_id, data)


_memory_adapter = SessionStoreAdapter()


async def agent_create_session(body: str):
    """Start a new chat session."""
    meta = store.create_session(title=body, session_id=body)
    return meta


async def agent_get_history(session_id: str):
    """Return the human-readable message history for a session."""
    if not store.get_session(session_id):
        raise HTTPException(404, "Session not found")
    messages = store.get_chat_history(session_id)
    return {"session_id": session_id, "messages": messages}


async def _agent_generate_title(
    first_message: str, run_config: RunConfig, agent: Agent
) -> str:
    """Ask the LLM for a short 4-word session title from the first user message."""
    try:
        result = await asyncio.wait_for(
            Runner.run(
                agent,
                f"Give a 4-word title (no quotes, no punctuation) that summarises this message: {first_message[:300]}",
                run_config=run_config,
            ),
            timeout=15,
        )
        title = str(result.final_output).strip()[:60]
        return title if title else first_message[:40]
    except Exception:
        return first_message[:40]


async def delete_settlements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Settlements)
    query = query.filter(and_(models.Settlements.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        settlements_deleted = record_to_delete.to_dict()
    else:
        settlements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settlements_deleted": settlements_deleted},
    }
    return res


async def post_group_members(
    request: Request,
    db: Session,
    raw_data: schemas.PostGroupMembers,
):
    group_id: Union[int, float] = raw_data.group_id
    user_id: Union[int, float] = raw_data.user_id

    record_to_be_added = {"user_id": user_id, "group_id": group_id}
    new_group_members = models.GroupMembers(**record_to_be_added)
    db.add(new_group_members)
    db.commit()
    db.refresh(new_group_members)
    group_members_inserted_record = new_group_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_inserted_record": group_members_inserted_record},
    }
    return res


async def post_settlements(
    request: Request,
    db: Session,
    raw_data: schemas.PostSettlements,
):
    group_id: Union[int, float] = raw_data.group_id
    payer_id: Union[int, float] = raw_data.payer_id
    payee_id: Union[int, float] = raw_data.payee_id
    amount: float = raw_data.amount
    settled_at_dt: str = convert_to_datetime(raw_data.settled_at_dt)

    record_to_be_added = {
        "amount": amount,
        "group_id": group_id,
        "payee_id": payee_id,
        "payer_id": payer_id,
        "settled_at_dt": settled_at_dt,
    }
    new_settlements = models.Settlements(**record_to_be_added)
    db.add(new_settlements)
    db.commit()
    db.refresh(new_settlements)
    settlements_inserted_record = new_settlements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settlements_inserted_record": settlements_inserted_record},
    }
    return res


async def get_users(
    request: Request,
    db: Session,
):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_groups(
    request: Request,
    db: Session,
):

    query = db.query(models.Groups)

    groups_all = query.all()
    groups_all = (
        [new_data.to_dict() for new_data in groups_all] if groups_all else groups_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_all": groups_all},
    }
    return res


async def get_groups_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Groups)
    query = query.filter(and_(models.Groups.id == id))

    groups_one = query.first()

    groups_one = (
        (groups_one.to_dict() if hasattr(groups_one, "to_dict") else vars(groups_one))
        if groups_one
        else groups_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_one": groups_one},
    }
    return res


async def get_group_members(
    request: Request,
    db: Session,
):

    query = db.query(models.GroupMembers)

    group_members_all = query.all()
    group_members_all = (
        [new_data.to_dict() for new_data in group_members_all]
        if group_members_all
        else group_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_all": group_members_all},
    }
    return res


async def get_expenses(
    request: Request,
    db: Session,
):

    query = db.query(models.Expenses)

    expenses_all = query.all()
    expenses_all = (
        [new_data.to_dict() for new_data in expenses_all]
        if expenses_all
        else expenses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_all": expenses_all},
    }
    return res


async def get_group_members_group_id(
    request: Request,
    db: Session,
    group_id: Union[int, float],
):

    query = db.query(models.GroupMembers)
    query = query.filter(and_(models.GroupMembers.group_id == group_id))

    group_members_one = query.first()

    group_members_one = (
        (
            group_members_one.to_dict()
            if hasattr(group_members_one, "to_dict")
            else vars(group_members_one)
        )
        if group_members_one
        else group_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_one": group_members_one},
    }
    return res


async def get_settlements_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Settlements)
    query = query.filter(and_(models.Settlements.id == id))

    settlements_one = query.first()

    settlements_one = (
        (
            settlements_one.to_dict()
            if hasattr(settlements_one, "to_dict")
            else vars(settlements_one)
        )
        if settlements_one
        else settlements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settlements_one": settlements_one},
    }
    return res


async def get_users_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    username: str = raw_data.username
    password_hash: str = raw_data.password_hash
    preferred_currency: str = raw_data.preferred_currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "username": username,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
            "preferred_currency": preferred_currency,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_expenses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    expenses_one = query.first()

    expenses_one = (
        (
            expenses_one.to_dict()
            if hasattr(expenses_one, "to_dict")
            else vars(expenses_one)
        )
        if expenses_one
        else expenses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_one": expenses_one},
    }
    return res


async def post_groups(
    request: Request,
    db: Session,
    raw_data: schemas.PostGroups,
):
    creator_id: Union[int, float] = raw_data.creator_id
    name: str = raw_data.name
    is_archived: Union[int, float] = raw_data.is_archived
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "creator_id": creator_id,
        "is_archived": is_archived,
        "created_at_dt": created_at_dt,
    }
    new_groups = models.Groups(**record_to_be_added)
    db.add(new_groups)
    db.commit()
    db.refresh(new_groups)
    groups_inserted_record = new_groups.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_inserted_record": groups_inserted_record},
    }
    return res


async def put_groups_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGroupsId,
):
    id: Union[int, float] = raw_data.id
    creator_id: Union[int, float] = raw_data.creator_id
    name: str = raw_data.name
    is_archived: Union[int, float] = raw_data.is_archived
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Groups)
    query = query.filter(and_(models.Groups.id == id))
    groups_edited_record = query.first()

    if groups_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "creator_id": creator_id,
            "is_archived": is_archived,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(groups_edited_record, key, value)

        db.commit()

        db.refresh(groups_edited_record)

        groups_edited_record = (
            groups_edited_record.to_dict()
            if hasattr(groups_edited_record, "to_dict")
            else vars(groups_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_edited_record": groups_edited_record},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    username: str = raw_data.username
    password_hash: str = raw_data.password_hash
    preferred_currency: str = raw_data.preferred_currency
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "username": username,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
        "preferred_currency": preferred_currency,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_expenses(
    request: Request,
    db: Session,
    raw_data: schemas.PostExpenses,
):
    group_id: Union[int, float] = raw_data.group_id
    payer_id: Union[int, float] = raw_data.payer_id
    amount: float = raw_data.amount
    incurred_at_dt: str = convert_to_datetime(raw_data.incurred_at_dt)
    split_details_json: str = raw_data.split_details_json

    record_to_be_added = {
        "amount": amount,
        "group_id": group_id,
        "payer_id": payer_id,
        "incurred_at_dt": incurred_at_dt,
        "split_details_json": split_details_json,
    }
    new_expenses = models.Expenses(**record_to_be_added)
    db.add(new_expenses)
    db.commit()
    db.refresh(new_expenses)
    expenses_inserted_record = new_expenses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_inserted_record": expenses_inserted_record},
    }
    return res


async def put_expenses_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutExpensesId,
):
    id: Union[int, float] = raw_data.id
    group_id: Union[int, float] = raw_data.group_id
    payer_id: Union[int, float] = raw_data.payer_id
    amount: float = raw_data.amount
    incurred_at_dt: str = convert_to_datetime(raw_data.incurred_at_dt)
    split_details_json: str = raw_data.split_details_json

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))
    expenses_edited_record = query.first()

    if expenses_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "group_id": group_id,
            "payer_id": payer_id,
            "incurred_at_dt": incurred_at_dt,
            "split_details_json": split_details_json,
        }.items():
            setattr(expenses_edited_record, key, value)

        db.commit()

        db.refresh(expenses_edited_record)

        expenses_edited_record = (
            expenses_edited_record.to_dict()
            if hasattr(expenses_edited_record, "to_dict")
            else vars(expenses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_edited_record": expenses_edited_record},
    }
    return res


async def put_settlements_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSettlementsId,
):
    id: Union[int, float] = raw_data.id
    group_id: Union[int, float] = raw_data.group_id
    payer_id: Union[int, float] = raw_data.payer_id
    payee_id: Union[int, float] = raw_data.payee_id
    amount: float = raw_data.amount
    settled_at_dt: str = convert_to_datetime(raw_data.settled_at_dt)

    query = db.query(models.Settlements)
    query = query.filter(and_(models.Settlements.id == id))
    settlements_edited_record = query.first()

    if settlements_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "group_id": group_id,
            "payee_id": payee_id,
            "payer_id": payer_id,
            "settled_at_dt": settled_at_dt,
        }.items():
            setattr(settlements_edited_record, key, value)

        db.commit()

        db.refresh(settlements_edited_record)

        settlements_edited_record = (
            settlements_edited_record.to_dict()
            if hasattr(settlements_edited_record, "to_dict")
            else vars(settlements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settlements_edited_record": settlements_edited_record},
    }
    return res


async def put_group_members_group_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutGroupMembersGroupId,
):
    group_id: Union[int, float] = raw_data.group_id
    user_id: Union[int, float] = raw_data.user_id

    query = db.query(models.GroupMembers)
    query = query.filter(and_(models.GroupMembers.group_id == group_id))
    group_members_edited_record = query.first()

    if group_members_edited_record:
        for key, value in {"user_id": user_id, "group_id": group_id}.items():
            setattr(group_members_edited_record, key, value)

        db.commit()

        db.refresh(group_members_edited_record)

        group_members_edited_record = (
            group_members_edited_record.to_dict()
            if hasattr(group_members_edited_record, "to_dict")
            else vars(group_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_edited_record": group_members_edited_record},
    }
    return res


async def delete_groups_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Groups)
    query = query.filter(and_(models.Groups.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        groups_deleted = record_to_delete.to_dict()
    else:
        groups_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"groups_deleted": groups_deleted},
    }
    return res


async def delete_group_members_group_id(
    request: Request,
    db: Session,
    group_id: Union[int, float],
):

    query = db.query(models.GroupMembers)
    query = query.filter(and_(models.GroupMembers.group_id == group_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        group_members_deleted = record_to_delete.to_dict()
    else:
        group_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"group_members_deleted": group_members_deleted},
    }
    return res


async def delete_expenses_id(
    request: Request,
    db: Session,
    id: Union[int, float],
):

    query = db.query(models.Expenses)
    query = query.filter(and_(models.Expenses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        expenses_deleted = record_to_delete.to_dict()
    else:
        expenses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"expenses_deleted": expenses_deleted},
    }
    return res


async def get_settlements(
    request: Request,
    db: Session,
):

    query = db.query(models.Settlements)

    settlements_all = query.all()
    settlements_all = (
        [new_data.to_dict() for new_data in settlements_all]
        if settlements_all
        else settlements_all
    )

    provider: str = None

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"settlements_all": settlements_all},
    }
    return res
