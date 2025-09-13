from sqlalchemy.orm import Session, aliased
from database import SessionLocal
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


async def delete_users_id(db: Session, id: int):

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


async def delete_loan_applications_id(db: Session, id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loan_applications_deleted = record_to_delete.to_dict()
    else:
        loan_applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_deleted": loan_applications_deleted},
    }
    return res


async def get_loan_applications(db: Session):

    query = db.query(models.LoanApplications)

    loan_applications_all = query.all()
    loan_applications_all = (
        [new_data.to_dict() for new_data in loan_applications_all]
        if loan_applications_all
        else loan_applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_all": loan_applications_all},
    }
    return res


async def get_loan_applications_id(db: Session, id: int):

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.id == id))

    loan_applications_one = query.first()

    loan_applications_one = (
        (
            loan_applications_one.to_dict()
            if hasattr(loan_applications_one, "to_dict")
            else vars(loan_applications_one)
        )
        if loan_applications_one
        else loan_applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_one": loan_applications_one},
    }
    return res


async def put_loan_applications_id(
    db: Session, raw_data: schemas.PutLoanApplicationsId
):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    full_name: str = raw_data.full_name
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    loan_amount: int = raw_data.loan_amount
    loan_purpose: str = raw_data.loan_purpose
    employment_status: str = raw_data.employment_status
    annual_income: int = raw_data.annual_income
    status: str = raw_data.status
    created_at: datetime.datetime = raw_data.created_at
    updated_at: datetime.datetime = raw_data.updated_at

    query = db.query(models.LoanApplications)
    query = query.filter(and_(models.LoanApplications.id == id))
    loan_applications_edited_record = query.first()

    if loan_applications_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "address": address,
            "user_id": user_id,
            "full_name": full_name,
            "created_at": created_at,
            "updated_at": updated_at,
            "loan_amount": loan_amount,
            "loan_purpose": loan_purpose,
            "phone_number": phone_number,
            "annual_income": annual_income,
            "employment_status": employment_status,
        }.items():
            setattr(loan_applications_edited_record, key, value)

        db.commit()
        db.refresh(loan_applications_edited_record)

        loan_applications_edited_record = (
            loan_applications_edited_record.to_dict()
            if hasattr(loan_applications_edited_record, "to_dict")
            else vars(loan_applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loan_applications_edited_record": loan_applications_edited_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "created_at": created_at,
        "password_hash": password_hash,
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


async def get_users(db: Session):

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


async def get_users_id(db: Session, id: int):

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


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "created_at": created_at,
            "password_hash": password_hash,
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


async def post_loan_applications(db: Session, raw_data: schemas.PostLoanApplications):
    user_id: int = raw_data.user_id
    full_name: str = raw_data.full_name
    phone_number: str = raw_data.phone_number
    address: str = raw_data.address
    loan_amount: int = raw_data.loan_amount
    loan_purpose: str = raw_data.loan_purpose
    employment_status: str = raw_data.employment_status
    annual_income: int = raw_data.annual_income
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "status": status,
        "address": address,
        "user_id": user_id,
        "full_name": full_name,
        "created_at": created_at,
        "updated_at": updated_at,
        "loan_amount": loan_amount,
        "loan_purpose": loan_purpose,
        "phone_number": phone_number,
        "annual_income": annual_income,
        "employment_status": employment_status,
    }
    new_loan_applications = models.LoanApplications(**record_to_be_added)
    db.add(new_loan_applications)
    db.commit()
    db.refresh(new_loan_applications)
    loan_applications_inserted_record = new_loan_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "loan_applications_inserted_record": loan_applications_inserted_record
        },
    }
    return res
