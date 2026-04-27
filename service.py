from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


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


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def get_quotes(request: Request, db: Session):

    query = db.query(models.Quotes)

    quotes_all = query.all()
    quotes_all = (
        [new_data.to_dict() for new_data in quotes_all] if quotes_all else quotes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quotes_all": quotes_all},
    }
    return res


async def get_quotes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Quotes)
    query = query.filter(and_(models.Quotes.id == id))

    quotes_one = query.first()

    quotes_one = (
        (quotes_one.to_dict() if hasattr(quotes_one, "to_dict") else vars(quotes_one))
        if quotes_one
        else quotes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quotes_one": quotes_one},
    }
    return res


async def post_quotes(
    request: Request,
    db: Session,
    raw_data: schemas.PostQuotes,
):
    user_id: Union[int, float] = raw_data.user_id
    share_token: str = raw_data.share_token
    client_name: str = raw_data.client_name
    total: float = raw_data.total
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "total": total,
        "status": status,
        "user_id": user_id,
        "client_name": client_name,
        "share_token": share_token,
        "created_at_dt": created_at_dt,
    }
    new_quotes = models.Quotes(**record_to_be_added)
    db.add(new_quotes)
    db.commit()
    db.refresh(new_quotes)
    quotes_inserted_record = new_quotes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quotes_inserted_record": quotes_inserted_record},
    }
    return res


async def put_quotes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutQuotesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    share_token: str = raw_data.share_token
    client_name: str = raw_data.client_name
    total: float = raw_data.total
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Quotes)
    query = query.filter(and_(models.Quotes.id == id))
    quotes_edited_record = query.first()

    if quotes_edited_record:
        for key, value in {
            "id": id,
            "total": total,
            "status": status,
            "user_id": user_id,
            "client_name": client_name,
            "share_token": share_token,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(quotes_edited_record, key, value)

        db.commit()

        db.refresh(quotes_edited_record)

        quotes_edited_record = (
            quotes_edited_record.to_dict()
            if hasattr(quotes_edited_record, "to_dict")
            else vars(quotes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quotes_edited_record": quotes_edited_record},
    }
    return res


async def delete_quotes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Quotes)
    query = query.filter(and_(models.Quotes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        quotes_deleted = record_to_delete.to_dict()
    else:
        quotes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"quotes_deleted": quotes_deleted},
    }
    return res


async def get_line_items(request: Request, db: Session):

    query = db.query(models.LineItems)

    line_items_all = query.all()
    line_items_all = (
        [new_data.to_dict() for new_data in line_items_all]
        if line_items_all
        else line_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"line_items_all": line_items_all},
    }
    return res


async def get_line_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.LineItems)
    query = query.filter(and_(models.LineItems.id == id))

    line_items_one = query.first()

    line_items_one = (
        (
            line_items_one.to_dict()
            if hasattr(line_items_one, "to_dict")
            else vars(line_items_one)
        )
        if line_items_one
        else line_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"line_items_one": line_items_one},
    }
    return res


async def post_line_items(
    request: Request,
    db: Session,
    raw_data: schemas.PostLineItems,
):
    quote_id: Union[int, float] = raw_data.quote_id
    description: str = raw_data.description
    quantity: float = raw_data.quantity
    unit_price: float = raw_data.unit_price
    sort_order: Union[int, float] = raw_data.sort_order

    record_to_be_added = {
        "quantity": quantity,
        "quote_id": quote_id,
        "sort_order": sort_order,
        "unit_price": unit_price,
        "description": description,
    }
    new_line_items = models.LineItems(**record_to_be_added)
    db.add(new_line_items)
    db.commit()
    db.refresh(new_line_items)
    line_items_inserted_record = new_line_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"line_items_inserted_record": line_items_inserted_record},
    }
    return res


async def put_line_items_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutLineItemsId,
):
    id: Union[int, float] = raw_data.id
    quote_id: Union[int, float] = raw_data.quote_id
    description: str = raw_data.description
    quantity: float = raw_data.quantity
    unit_price: float = raw_data.unit_price
    sort_order: Union[int, float] = raw_data.sort_order

    query = db.query(models.LineItems)
    query = query.filter(and_(models.LineItems.id == id))
    line_items_edited_record = query.first()

    if line_items_edited_record:
        for key, value in {
            "id": id,
            "quantity": quantity,
            "quote_id": quote_id,
            "sort_order": sort_order,
            "unit_price": unit_price,
            "description": description,
        }.items():
            setattr(line_items_edited_record, key, value)

        db.commit()

        db.refresh(line_items_edited_record)

        line_items_edited_record = (
            line_items_edited_record.to_dict()
            if hasattr(line_items_edited_record, "to_dict")
            else vars(line_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"line_items_edited_record": line_items_edited_record},
    }
    return res


async def delete_line_items_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.LineItems)
    query = query.filter(and_(models.LineItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        line_items_deleted = record_to_delete.to_dict()
    else:
        line_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"line_items_deleted": line_items_deleted},
    }
    return res
