from enum import Enum
class Task_Priority_Enum(str,Enum):
    LOW='low'
    MEDIUM='medium'
    HIGH='high'

class Task_Status_Enum(str,Enum):
    PENDING='pending'
    COMPLETED='completed'

class User_Roles_Enum(str,Enum):
    USER='user'
    ADMIN='admin'