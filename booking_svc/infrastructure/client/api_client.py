import aiohttp
#from
class ApiClient():
    def __init__(self):
        self.url = {"user": 'http://user_container:8002/get_me', "price": "http://hotel_container:8001/price/"}

    async def fetch(self, session, url, headers):
        async with session.post(url, headers=headers) as response:
            return await response.json()
    async def get(self, session, url, headers):
        async with session.get(url, headers=headers) as response:
            return await response.json()
    async def get_user(self, token):
        headers = {
            'X-Auth-Token': token
        }
        async with aiohttp.ClientSession() as session:
            response = await self.fetch(session, self.url["user"], headers)
            return response
    async def get_price(self, room_id, hotel_id):
        url_new = self.url["price"] + str(hotel_id) + "/" + str(room_id)
        async with aiohttp.ClientSession() as session:
            response = await self.get(session, url_new, headers={})
            return response
