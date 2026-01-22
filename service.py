from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "role": role,
        "email": email,
        "status": status,
        "password": password,
        "created_at": created_at,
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


async def get_companies(request: Request, db: Session):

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
        "data": {"companies_all": companies_all},
    }
    return res


async def get_applications(request: Request, db: Session):

    query = db.query(models.Applications)

    applications_all = query.all()
    applications_all = (
        [new_data.to_dict() for new_data in applications_all]
        if applications_all
        else applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_all": applications_all},
    }
    return res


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


async def get_jobs(request: Request, db: Session):

    query = db.query(models.Jobs)

    jobs_all = query.all()
    jobs_all = [new_data.to_dict() for new_data in jobs_all] if jobs_all else jobs_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jobs_all": jobs_all},
    }
    return res


async def get_categories(request: Request, db: Session):

    query = db.query(models.Categories)

    categories_all = query.all()
    categories_all = (
        [new_data.to_dict() for new_data in categories_all]
        if categories_all
        else categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_all": categories_all},
    }
    return res


async def get_applications_application_id(
    request: Request, db: Session, application_id: Union[int, float]
):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.application_id == application_id))

    applications_one = query.first()

    applications_one = (
        (
            applications_one.to_dict()
            if hasattr(applications_one, "to_dict")
            else vars(applications_one)
        )
        if applications_one
        else applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_one": applications_one},
    }
    return res


async def get_companies_company_id(
    request: Request, db: Session, company_id: Union[int, float]
):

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
        "data": {"companies_one": companies_one},
    }
    return res


async def get_jobs_job_id(request: Request, db: Session, job_id: Union[int, float]):

    query = db.query(models.Jobs)
    query = query.filter(and_(models.Jobs.job_id == job_id))

    jobs_one = query.first()

    jobs_one = (
        (jobs_one.to_dict() if hasattr(jobs_one, "to_dict") else vars(jobs_one))
        if jobs_one
        else jobs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jobs_one": jobs_one},
    }
    return res


async def get_users_user_id(request: Request, db: Session, user_id: Union[int, float]):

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
        "data": {"users_one": users_one},
    }
    return res


async def get_categories_category_id(
    request: Request, db: Session, category_id: Union[int, float]
):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.category_id == category_id))

    categories_one = query.first()

    categories_one = (
        (
            categories_one.to_dict()
            if hasattr(categories_one, "to_dict")
            else vars(categories_one)
        )
        if categories_one
        else categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_one": categories_one},
    }
    return res


async def post_applications(
    request: Request,
    db: Session,
    raw_data: schemas.PostApplications,
):
    job_id: Union[int, float] = raw_data.job_id
    user_id: Union[int, float] = raw_data.user_id
    resume: str = raw_data.resume
    status: str = raw_data.status
    applied_at: datetime.datetime = raw_data.applied_at

    record_to_be_added = {
        "job_id": job_id,
        "resume": resume,
        "status": status,
        "user_id": user_id,
        "applied_at": applied_at,
    }
    new_applications = models.Applications(**record_to_be_added)
    db.add(new_applications)
    db.commit()
    db.refresh(new_applications)
    applications_inserted_record = new_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_inserted_record": applications_inserted_record},
    }
    return res


async def post_companies(
    request: Request,
    db: Session,
    raw_data: schemas.PostCompanies,
):
    user_id: Union[int, float] = raw_data.user_id
    company_name: str = raw_data.company_name
    description: str = raw_data.description
    location: str = raw_data.location
    website: str = raw_data.website

    record_to_be_added = {
        "user_id": user_id,
        "website": website,
        "location": location,
        "description": description,
        "company_name": company_name,
    }
    new_companies = models.Companies(**record_to_be_added)
    db.add(new_companies)
    db.commit()
    db.refresh(new_companies)
    companies_inserted_record = new_companies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"companies_inserted_record": companies_inserted_record},
    }
    return res


async def post_jobs(
    request: Request,
    db: Session,
    raw_data: schemas.PostJobs,
):
    company_id: Union[int, float] = raw_data.company_id
    category_id: Union[int, float] = raw_data.category_id
    title: str = raw_data.title
    description: str = raw_data.description
    location: str = raw_data.location
    salary: str = raw_data.salary
    job_type: str = raw_data.job_type
    status: str = raw_data.status
    posted_at: datetime.datetime = raw_data.posted_at

    record_to_be_added = {
        "title": title,
        "salary": salary,
        "status": status,
        "job_type": job_type,
        "location": location,
        "posted_at": posted_at,
        "company_id": company_id,
        "category_id": category_id,
        "description": description,
    }
    new_jobs = models.Jobs(**record_to_be_added)
    db.add(new_jobs)
    db.commit()
    db.refresh(new_jobs)
    jobs_inserted_record = new_jobs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jobs_inserted_record": jobs_inserted_record},
    }
    return res


async def post_categories(
    request: Request,
    db: Session,
    raw_data: schemas.PostCategories,
):
    category_name: str = raw_data.category_name

    record_to_be_added = {"category_name": category_name}
    new_categories = models.Categories(**record_to_be_added)
    db.add(new_categories)
    db.commit()
    db.refresh(new_categories)
    categories_inserted_record = new_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_inserted_record": categories_inserted_record},
    }
    return res


async def put_applications_application_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutApplicationsApplicationId,
):
    application_id: Union[int, float] = raw_data.application_id
    job_id: Union[int, float] = raw_data.job_id
    user_id: Union[int, float] = raw_data.user_id
    resume: str = raw_data.resume
    status: str = raw_data.status
    applied_at: datetime.datetime = raw_data.applied_at

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.application_id == application_id))
    applications_edited_record = query.first()

    if applications_edited_record:
        for key, value in {
            "job_id": job_id,
            "resume": resume,
            "status": status,
            "user_id": user_id,
            "applied_at": applied_at,
            "application_id": application_id,
        }.items():
            setattr(applications_edited_record, key, value)

        db.commit()

        db.refresh(applications_edited_record)

        applications_edited_record = (
            applications_edited_record.to_dict()
            if hasattr(applications_edited_record, "to_dict")
            else vars(applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_edited_record": applications_edited_record},
    }
    return res


async def put_users_user_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersUserId,
):
    user_id: Union[int, float] = raw_data.user_id
    name: str = raw_data.name
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.user_id == user_id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "name": name,
            "role": role,
            "email": email,
            "status": status,
            "user_id": user_id,
            "password": password,
            "created_at": created_at,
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


async def put_companies_company_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCompaniesCompanyId,
):
    company_id: Union[int, float] = raw_data.company_id
    user_id: Union[int, float] = raw_data.user_id
    company_name: str = raw_data.company_name
    description: str = raw_data.description
    location: str = raw_data.location
    website: str = raw_data.website

    query = db.query(models.Companies)
    query = query.filter(and_(models.Companies.company_id == company_id))
    companies_edited_record = query.first()

    if companies_edited_record:
        for key, value in {
            "user_id": user_id,
            "website": website,
            "location": location,
            "company_id": company_id,
            "description": description,
            "company_name": company_name,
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
        "data": {"companies_edited_record": companies_edited_record},
    }
    return res


async def put_jobs_job_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutJobsJobId,
):
    job_id: Union[int, float] = raw_data.job_id
    company_id: Union[int, float] = raw_data.company_id
    category_id: Union[int, float] = raw_data.category_id
    title: str = raw_data.title
    description: str = raw_data.description
    location: str = raw_data.location
    salary: str = raw_data.salary
    job_type: str = raw_data.job_type
    status: str = raw_data.status
    posted_at: datetime.datetime = raw_data.posted_at

    query = db.query(models.Jobs)
    query = query.filter(and_(models.Jobs.job_id == job_id))
    jobs_edited_record = query.first()

    if jobs_edited_record:
        for key, value in {
            "title": title,
            "job_id": job_id,
            "salary": salary,
            "status": status,
            "job_type": job_type,
            "location": location,
            "posted_at": posted_at,
            "company_id": company_id,
            "category_id": category_id,
            "description": description,
        }.items():
            setattr(jobs_edited_record, key, value)

        db.commit()

        db.refresh(jobs_edited_record)

        jobs_edited_record = (
            jobs_edited_record.to_dict()
            if hasattr(jobs_edited_record, "to_dict")
            else vars(jobs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jobs_edited_record": jobs_edited_record},
    }
    return res


async def put_categories_category_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCategoriesCategoryId,
):
    category_id: Union[int, float] = raw_data.category_id
    category_name: str = raw_data.category_name

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.category_id == category_id))
    categories_edited_record = query.first()

    if categories_edited_record:
        for key, value in {
            "category_id": category_id,
            "category_name": category_name,
        }.items():
            setattr(categories_edited_record, key, value)

        db.commit()

        db.refresh(categories_edited_record)

        categories_edited_record = (
            categories_edited_record.to_dict()
            if hasattr(categories_edited_record, "to_dict")
            else vars(categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_edited_record": categories_edited_record},
    }
    return res


async def delete_applications_application_id(
    request: Request, db: Session, application_id: Union[int, float]
):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.application_id == application_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        applications_deleted = record_to_delete.to_dict()
    else:
        applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_deleted": applications_deleted},
    }
    return res


async def delete_users_user_id(
    request: Request, db: Session, user_id: Union[int, float]
):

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
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_companies_company_id(
    request: Request, db: Session, company_id: Union[int, float]
):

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
        "data": {"companies_deleted": companies_deleted},
    }
    return res


async def delete_jobs_job_id(request: Request, db: Session, job_id: Union[int, float]):

    query = db.query(models.Jobs)
    query = query.filter(and_(models.Jobs.job_id == job_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        jobs_deleted = record_to_delete.to_dict()
    else:
        jobs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jobs_deleted": jobs_deleted},
    }
    return res


async def delete_categories_category_id(
    request: Request, db: Session, category_id: Union[int, float]
):

    query = db.query(models.Categories)
    query = query.filter(and_(models.Categories.category_id == category_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        categories_deleted = record_to_delete.to_dict()
    else:
        categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"categories_deleted": categories_deleted},
    }
    return res
