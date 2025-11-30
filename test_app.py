import unittest
import json
from app import app
from time_utils import convert_time, get_time_in_zone
from ai_assistant import process_query

class TimeZoneTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_home_status_code(self):
        result = self.app.get('/')
        self.assertEqual(result.status_code, 200)

    def test_api_convert(self):
        # Test conversion from UTC to US/Eastern
        payload = {
            'time': '2023-10-27 12:00:00',
            'source_zone': 'UTC',
            'target_zone': 'US/Eastern'
        }
        result = self.app.post('/api/convert', 
                               data=json.dumps(payload),
                               content_type='application/json')
        data = json.loads(result.data)
        self.assertTrue(data['success'])
        # 12:00 UTC is 08:00 EDT (or EST depending on date, Oct 27 is EDT -4)
        # 12 - 4 = 8
        self.assertIn('08:00:00', data['result'])

    def test_api_chat_time_query(self):
        payload = {'message': 'time in Tokyo'}
        result = self.app.post('/api/chat',
                               data=json.dumps(payload),
                               content_type='application/json')
        data = json.loads(result.data)
        self.assertIn('The current time in Asia/Tokyo is', data['response'])

    def test_api_chat_greeting(self):
        payload = {'message': 'Hello'}
        result = self.app.post('/api/chat',
                               data=json.dumps(payload),
                               content_type='application/json')
        data = json.loads(result.data)
        self.assertIn('Hello! I am your Time Zone Assistant', data['response'])

    def test_time_utils_logic(self):
        # Test direct logic
        res = convert_time('2023-01-01 12:00:00', 'UTC', 'UTC')
        self.assertIn('12:00:00', res)

if __name__ == '__main__':
    unittest.main()
