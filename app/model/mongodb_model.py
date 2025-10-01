from pydantic import BaseModel, Field
from typing import Optional, List
from bson import ObjectId
from datetime import datetime


# Helper para converter ObjectId em string
class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("ObjectId inválido")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_json_schema__(cls, field_schema):
        field_schema.update(type="string")


# Modelo Pydantic para o documento
class DocumentoModel(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id", default=None)
    sender: str = Field(..., min_length=1, max_length=200)
    links: List[str] = Field(default=[])
    planType: str = Field(..., min_length=1, max_length=200)
    minLinks: int = Field(..., min_length=1)
    maxLinks: int = Field(..., min_length=1, default=25)
    createdAt: Optional[datetime] = None
    updatedAt: Optional[datetime] = None
    isActive: bool = Field(..., default=True)

    class Config:
        populate_by_name = True
        json_encoders = {ObjectId: str}
        json_schema_extra = {
            "example": {
                "sender": "1234567890",
                "links": ["https://www.google.com", "https://www.yahoo.com"],
                "planType": "free",
                "minLinks": 1,
                "maxLinks": 25,
                "createdAt": "2021-01-01",
                "updatedAt": "2021-01-01",
                "isActive": True
            }
        }


class DocumentoCreate(BaseModel):
    sender: str = Field(..., min_length=1, max_length=200)
    links: List[str] = Field(default=[])
    planType: str = Field(..., min_length=1, max_length=200)
    minLinks: int = Field(..., min_length=1)
    maxLinks: int = Field(..., min_length=1, default=25)
    createdAt: Optional[datetime] = None
    updatedAt: Optional[datetime] = None
    isActive: bool = Field(..., default=True)


class DocumentoUpdate(BaseModel):
    sender: Optional[str] = Field(None, min_length=1, max_length=200)
    links: Optional[List[str]] = Field(default=[])
    planType: Optional[str] = Field(None, min_length=1, max_length=200)
    minLinks: Optional[int] = Field(None, min_length=1)
    maxLinks: Optional[int] = Field(None, min_length=1, default=25)
    updatedAt: Optional[datetime] = None
    isActive: Optional[bool] = Field(None, default=True)