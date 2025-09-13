from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    full_name: str
    email: str
    password_hash: str
    role: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    full_name: str
    email: str
    password_hash: str
    role: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class LoanApplications(BaseModel):
    user_id: Optional[int]=None
    full_name: str
    phone_number: str
    address: str
    loan_amount: int
    loan_purpose: Optional[str]=None
    employment_status: Optional[str]=None
    annual_income: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadLoanApplications(BaseModel):
    user_id: Optional[int]=None
    full_name: str
    phone_number: str
    address: str
    loan_amount: int
    loan_purpose: Optional[str]=None
    employment_status: Optional[str]=None
    annual_income: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PutLoanApplicationsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    loan_amount: Optional[int]=None
    loan_purpose: Optional[str]=None
    employment_status: Optional[str]=None
    annual_income: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    full_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostLoanApplications(BaseModel):
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    address: Optional[str]=None
    loan_amount: Optional[int]=None
    loan_purpose: Optional[str]=None
    employment_status: Optional[str]=None
    annual_income: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

