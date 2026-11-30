import datetime
import time
from iqoptionapi.ws.chanels.base import Base
from pprint import pprint


class Close_position(Base):
    name = "sendMessage"
    def __call__(self,position_id:int, instrument_type:str):
        data = {
            "name":f"{instrument_type}.close-position",
            "version":"1.0",
            "body":{
                "position_id":position_id
                }
        }
        pprint(data)
        self.send_websocket_request(self.name, data)
 
