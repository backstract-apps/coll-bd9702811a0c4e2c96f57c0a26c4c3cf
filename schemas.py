from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Companies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    business_type: Optional[str]=None
    user_id: Optional[int]=None


class ReadCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    business_type: Optional[str]=None
    user_id: Optional[int]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None


class ReadContacts(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None
    class Config:
        from_attributes = True


class Deals(BaseModel):
    value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date: Optional[datetime.date]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    user_id: Optional[int]=None


class ReadDeals(BaseModel):
    value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date: Optional[datetime.date]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    user_id: Optional[int]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    activity_date: Optional[datetime.date]=None
    activity_type: Optional[str]=None
    summary: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    deal_id: Optional[int]=None
    user_id: Optional[int]=None


class ReadActivities(BaseModel):
    activity_date: Optional[datetime.date]=None
    activity_type: Optional[str]=None
    summary: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    deal_id: Optional[int]=None
    user_id: Optional[int]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    class Config:
        from_attributes = True




class PostContacts(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    business_type: Optional[str]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    business_type: Optional[str]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutContactsContactId(BaseModel):
    contact_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    job_title: Optional[str]=None
    phone_number: Optional[str]=None
    email_address: Optional[str]=None
    company_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostDeals(BaseModel):
    value: Optional[Any]=None
    stage: Optional[str]=None
    expected_close_date: Optional[Any]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutDealsDealId(BaseModel):
    deal_id: Optional[int]=None
    value: Optional[Any]=None
    stage: Optional[str]=None
    expected_close_date: Optional[Any]=None
    company_id: Optional[int]=None
    contact_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    activity_date: Optional[Any]=None
    activity_type: Optional[str]=None
    summary: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    deal_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutActivitiesActivityId(BaseModel):
    activity_id: Optional[int]=None
    activity_date: Optional[Any]=None
    activity_type: Optional[str]=None
    summary: Optional[str]=None
    contact_id: Optional[int]=None
    company_id: Optional[int]=None
    deal_id: Optional[int]=None
    user_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True

