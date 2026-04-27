from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Quotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    client_name: Optional[str]=None
    total: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadQuotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    client_name: Optional[str]=None
    total: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LineItems(BaseModel):
    quote_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    quantity: Optional[float]=None
    unit_price: Optional[float]=None
    sort_order: Optional[Union[int, float]]=None


class ReadLineItems(BaseModel):
    quote_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    quantity: Optional[float]=None
    unit_price: Optional[float]=None
    sort_order: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostQuotes(BaseModel):
    user_id: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    client_name: Optional[str]=None
    total: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutQuotesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    client_name: Optional[str]=None
    total: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLineItems(BaseModel):
    quote_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    quantity: Optional[Any]=None
    unit_price: Optional[Any]=None
    sort_order: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutLineItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    quote_id: Optional[Union[int, float]]=None
    description: Optional[str]=None
    quantity: Optional[Any]=None
    unit_price: Optional[Any]=None
    sort_order: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetQuotesIdQueryParams(BaseModel):
    """Query parameter validation for get_quotes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteQuotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_quotes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLineItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_line_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLineItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_line_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
