from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict


class ListingBase(BaseModel):
    business_name: str
    category: str
    city: str
    address: Optional[str] = None
    phone: Optional[str] = None
    source: str


class ListingCreate(ListingBase):
    pass


class BulkListingCreate(BaseModel):
    listings: List[ListingCreate]


class ListingOut(ListingBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: Optional[datetime] = None


class CountItem(BaseModel):
    label: str
    count: int


class DashboardSummary(BaseModel):
    total_listings: int
    total_cities: int
    total_categories: int
    total_sources: int
