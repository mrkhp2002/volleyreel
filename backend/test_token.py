import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from app.utils.security import create_access_token
print(create_access_token(data={'sub': 'kanchanaz2002@gmail.com'}))
