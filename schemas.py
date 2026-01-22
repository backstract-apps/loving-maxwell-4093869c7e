from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Applications(BaseModel):
    job_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    resume: Optional[str]=None
    status: Optional[Any]=None
    applied_at: Optional[datetime.time]=None


class ReadApplications(BaseModel):
    job_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    resume: Optional[str]=None
    status: Optional[Any]=None
    applied_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Jobs(BaseModel):
    company_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    location: Optional[str]=None
    salary: Optional[str]=None
    job_type: Optional[Any]=None
    status: Optional[Any]=None
    posted_at: Optional[datetime.time]=None


class ReadJobs(BaseModel):
    company_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    location: Optional[str]=None
    salary: Optional[str]=None
    job_type: Optional[Any]=None
    status: Optional[Any]=None
    posted_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Companies(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    description: Optional[str]=None
    location: Optional[str]=None
    website: Optional[str]=None


class ReadCompanies(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    description: Optional[str]=None
    location: Optional[str]=None
    website: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[Any]=None
    status: Optional[Any]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[Any]=None
    status: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    category_name: Optional[str]=None


class ReadCategories(BaseModel):
    category_name: Optional[str]=None
    class Config:
        from_attributes = True


class MaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None


class ReadMaysonRequestLogger(BaseModel):
    ts_utc: datetime.time
    method: Optional[str]=None
    path: Optional[str]=None
    status_code: Optional[Union[int, float]]=None
    duration_ms: Optional[Any]=None
    client_ip: Optional[str]=None
    user_agent: Optional[str]=None
    content_length: Optional[Union[int, float]]=None
    query_params: Optional[str]=None
    style: Optional[str]=None
    message: Optional[str]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostApplications(BaseModel):
    job_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    resume: Optional[str]=None
    status: Optional[str]=None
    applied_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCompanies(BaseModel):
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    description: Optional[str]=None
    location: Optional[str]=None
    website: Optional[str]=None

    class Config:
        from_attributes = True



class PostJobs(BaseModel):
    company_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    location: Optional[str]=None
    salary: Optional[str]=None
    job_type: Optional[str]=None
    status: Optional[str]=None
    posted_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    category_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutApplicationsApplicationId(BaseModel):
    application_id: Union[int, float] = Field(...)
    job_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    resume: Optional[str]=None
    status: Optional[str]=None
    applied_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutUsersUserId(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCompaniesCompanyId(BaseModel):
    company_id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    company_name: Optional[str]=None
    description: Optional[str]=None
    location: Optional[str]=None
    website: Optional[str]=None

    class Config:
        from_attributes = True



class PutJobsJobId(BaseModel):
    job_id: Union[int, float] = Field(...)
    company_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    description: Optional[str]=None
    location: Optional[str]=None
    salary: Optional[str]=None
    job_type: Optional[str]=None
    status: Optional[str]=None
    posted_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutCategoriesCategoryId(BaseModel):
    category_id: Union[int, float] = Field(...)
    category_name: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetApplicationsApplicationIdQueryParams(BaseModel):
    """Query parameter validation for get_applications_application_id"""
    application_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetCompaniesCompanyIdQueryParams(BaseModel):
    """Query parameter validation for get_companies_company_id"""
    company_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetJobsJobIdQueryParams(BaseModel):
    """Query parameter validation for get_jobs_job_id"""
    job_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetCategoriesCategoryIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_category_id"""
    category_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteApplicationsApplicationIdQueryParams(BaseModel):
    """Query parameter validation for delete_applications_application_id"""
    application_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteCompaniesCompanyIdQueryParams(BaseModel):
    """Query parameter validation for delete_companies_company_id"""
    company_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteJobsJobIdQueryParams(BaseModel):
    """Query parameter validation for delete_jobs_job_id"""
    job_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteCategoriesCategoryIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_category_id"""
    category_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
