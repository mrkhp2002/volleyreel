import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from fastapi.testclient import TestClient
from app.main import app
from app.utils.security import create_access_token

token = create_access_token(data={'sub': 'kanchanaz2002@gmail.com'})
client = TestClient(app)
try:
    response = client.get('/api/matches/', headers={'Authorization': f'Bearer {token}'})
    print('STATUS CODE:', response.status_code)
    print('RESPONSE:', response.text)
except Exception as e:
    import traceback
    traceback.print_exc()
