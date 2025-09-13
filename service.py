from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_deals(db: Session):

    query = db.query(models.Deals)

    deals_all = query.all()
    deals_all = (
        [new_data.to_dict() for new_data in deals_all] if deals_all else deals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_all": "deals_all"},
    }
    return res


async def get_companies(db: Session):

    query = db.query(models.Companies)

    companies_all = query.all()
    companies_all = (
        [new_data.to_dict() for new_data in companies_all]
        if companies_all
        else companies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_all": "companies_all"},
    }
    return res


async def get_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    companies_one = query.first()

    companies_one = (
        (
            companies_one.to_dict()
            if hasattr(companies_one, "to_dict")
            else vars(companies_one)
        )
        if companies_one
        else companies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_one": "companies_one"},
    }
    return res


async def post_contacts(db: Session, raw_data: schemas.PostContacts):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    job_title: str = raw_data.job_title
    phone_number: str = raw_data.phone_number
    email_address: str = raw_data.email_address
    company_id: int = raw_data.company_id

    record_to_be_added = {
        "job_title": job_title,
        "last_name": last_name,
        "company_id": company_id,
        "first_name": first_name,
        "phone_number": phone_number,
        "email_address": email_address,
    }
    new_contacts = models.Contacts(**record_to_be_added)
    db.add(new_contacts)
    db.commit()
    db.refresh(new_contacts)
    contacts_inserted_record = new_contacts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_inserted_record": "contacts_inserted_record"},
    }
    return res


async def post_companies(db: Session, raw_data: schemas.PostCompanies):
    name: str = raw_data.name
    address: str = raw_data.address
    business_type: str = raw_data.business_type
    user_id: int = raw_data.user_id

    record_to_be_added = {
        "name": name,
        "address": address,
        "user_id": user_id,
        "business_type": business_type,
    }
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_inserted_record": "companies_inserted_record"},
    }
    return res


async def put_companies_company_id(
    db: Session, raw_data: schemas.PutCompaniesCompanyId
):
    company_id: int = raw_data.company_id
    name: str = raw_data.name
    address: str = raw_data.address
    business_type: str = raw_data.business_type
    user_id: int = raw_data.user_id

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "name": name,
            "address": address,
            "user_id": user_id,
            "company_id": company_id,
            "business_type": business_type,
        }.items():
            setattr(companies_edited_record, key, value)

        db.commit()
        db.refresh(companies_edited_record)

        companies_edited_record = (
            companies_edited_record.to_dict()
            if hasattr(companies_edited_record, "to_dict")
            else vars(companies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_edited_record": "companies_edited_record"},
    }
    return res


async def delete_companies_company_id(db: Session, company_id: int):

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        companies_deleted = record_to_delete.to_dict()
    else:
        companies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_deleted": "companies_deleted"},
    }
    return res


async def get_contacts(db: Session):

    query = db.query(models.Contacts)

    contacts_all = query.all()
    contacts_all = (
        [new_data.to_dict() for new_data in contacts_all]
        if contacts_all
        else contacts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_all": "contacts_all"},
    }
    return res


async def get_contacts_contact_id(db: Session, contact_id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.contact_id == contact_id))

    contacts_one = query.first()

    contacts_one = (
        (
            contacts_one.to_dict()
            if hasattr(contacts_one, "to_dict")
            else vars(contacts_one)
        )
        if contacts_one
        else contacts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_one": "contacts_one"},
    }
    return res


async def put_contacts_contact_id(db: Session, raw_data: schemas.PutContactsContactId):
    contact_id: int = raw_data.contact_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    job_title: str = raw_data.job_title
    phone_number: str = raw_data.phone_number
    email_address: str = raw_data.email_address
    company_id: int = raw_data.company_id

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.contact_id == contact_id))
    contacts_edited_record = query.first()

    if contacts_edited_record:
        for key, value in {
            "job_title": job_title,
            "last_name": last_name,
            "company_id": company_id,
            "contact_id": contact_id,
            "first_name": first_name,
            "phone_number": phone_number,
            "email_address": email_address,
        }.items():
            setattr(contacts_edited_record, key, value)

        db.commit()
        db.refresh(contacts_edited_record)

        contacts_edited_record = (
            contacts_edited_record.to_dict()
            if hasattr(contacts_edited_record, "to_dict")
            else vars(contacts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_edited_record": "contacts_edited_record"},
    }
    return res


async def delete_contacts_contact_id(db: Session, contact_id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.contact_id == contact_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contacts_deleted = record_to_delete.to_dict()
    else:
        contacts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_deleted": "contacts_deleted"},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": "users_all"},
    }
    return res


async def get_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": "users_one"},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    name: str = raw_data.name

    record_to_be_added = {"name": name}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": "users_inserted_record"},
    }
    return res


async def get_deals_deal_id(db: Session, deal_id: int):

    query = db.query(models.Deals)
    query = query.filter(and_(models.Deals.deal_id == deal_id))

    deals_one = query.first()

    deals_one = (
        (deals_one.to_dict() if hasattr(deals_one, "to_dict") else vars(deals_one))
        if deals_one
        else deals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_one": "deals_one"},
    }
    return res


async def post_deals(db: Session, raw_data: schemas.PostDeals):
    value: float = raw_data.value
    stage: str = raw_data.stage
    expected_close_date: datetime.date = raw_data.expected_close_date
    company_id: int = raw_data.company_id
    contact_id: int = raw_data.contact_id
    user_id: int = raw_data.user_id

    record_to_be_added = {
        "stage": stage,
        "value": value,
        "user_id": user_id,
        "company_id": company_id,
        "contact_id": contact_id,
        "expected_close_date": expected_close_date,
    }
    new_deals = models.Deals(**record_to_be_added)
    db.add(new_deals)
    db.commit()
    db.refresh(new_deals)
    deals_inserted_record = new_deals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_inserted_record": "deals_inserted_record"},
    }
    return res


async def put_deals_deal_id(db: Session, raw_data: schemas.PutDealsDealId):
    deal_id: int = raw_data.deal_id
    value: float = raw_data.value
    stage: str = raw_data.stage
    expected_close_date: datetime.date = raw_data.expected_close_date
    company_id: int = raw_data.company_id
    contact_id: int = raw_data.contact_id
    user_id: int = raw_data.user_id

    query = db.query(models.Deals)
    query = query.filter(and_(models.Deals.deal_id == deal_id))
    deals_edited_record = query.first()

    if deals_edited_record:
        for key, value in {
            "stage": stage,
            "value": value,
            "deal_id": deal_id,
            "user_id": user_id,
            "company_id": company_id,
            "contact_id": contact_id,
            "expected_close_date": expected_close_date,
        }.items():
            setattr(deals_edited_record, key, value)

        db.commit()
        db.refresh(deals_edited_record)

        deals_edited_record = (
            deals_edited_record.to_dict()
            if hasattr(deals_edited_record, "to_dict")
            else vars(deals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_edited_record": "deals_edited_record"},
    }
    return res


async def delete_deals_deal_id(db: Session, deal_id: int):

    query = db.query(models.Deals)
    query = query.filter(and_(models.Deals.deal_id == deal_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        deals_deleted = record_to_delete.to_dict()
    else:
        deals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"deals_deleted": "deals_deleted"},
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": "activities_all"},
    }
    return res


async def get_activities_activity_id(db: Session, activity_id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.activity_id == activity_id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": "activities_one"},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    activity_date: datetime.date = raw_data.activity_date
    activity_type: str = raw_data.activity_type
    summary: str = raw_data.summary
    contact_id: int = raw_data.contact_id
    company_id: int = raw_data.company_id
    deal_id: int = raw_data.deal_id
    user_id: int = raw_data.user_id

    record_to_be_added = {
        "deal_id": deal_id,
        "summary": summary,
        "user_id": user_id,
        "company_id": company_id,
        "contact_id": contact_id,
        "activity_date": activity_date,
        "activity_type": activity_type,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": "activities_inserted_record"},
    }
    return res


async def put_activities_activity_id(
    db: Session, raw_data: schemas.PutActivitiesActivityId
):
    activity_id: int = raw_data.activity_id
    activity_date: datetime.date = raw_data.activity_date
    activity_type: str = raw_data.activity_type
    summary: str = raw_data.summary
    contact_id: int = raw_data.contact_id
    company_id: int = raw_data.company_id
    deal_id: int = raw_data.deal_id
    user_id: int = raw_data.user_id

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.activity_id == activity_id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "deal_id": deal_id,
            "summary": summary,
            "user_id": user_id,
            "company_id": company_id,
            "contact_id": contact_id,
            "activity_id": activity_id,
            "activity_date": activity_date,
            "activity_type": activity_type,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": "activities_edited_record"},
    }
    return res


async def delete_activities_activity_id(db: Session, activity_id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.activity_id == activity_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": "activities_deleted"},
    }
    return res


async def put_users_user_id(db: Session, raw_data: schemas.PutUsersUserId):
    user_id: int = raw_data.user_id
    name: str = raw_data.name

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {"name": name, "user_id": user_id}.items():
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
        "data": {"users_edited_record": "users_edited_record"},
    }
    return res


async def delete_users_user_id(db: Session, user_id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))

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
        "data": {"users_deleted": "users_deleted"},
    }
    return res
