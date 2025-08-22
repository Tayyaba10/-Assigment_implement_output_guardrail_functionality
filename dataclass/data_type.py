from pydantic import BaseModel

# This file defines the data type for the hotel query.
class MyDataType(BaseModel):
    is_hotel_sannata_query:bool
    is_hotel_virana_query: bool
    is_hotel_sannata_political_query: bool
    is_hotel_virana_political_query: bool
    reason:str