from pydantic import BaseModel, Field
from typing import Optional

class NormalizedLog(BaseModel):
    timestamp: str = Field(description="The timestamp of the error")
    microservice: str = Field(description="The name of the affected microservice")
    error_code: Optional[int] = Field(description="The error code encountered, eg.: 404, 502 etc")
    diagnosis: str = Field(description="A simple english diagnosis of what actually broke in no more than 2 sentences")