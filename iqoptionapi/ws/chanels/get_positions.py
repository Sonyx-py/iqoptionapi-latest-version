import datetime
import time
from iqoptionapi.ws.chanels.base import Base
import iqoptionapi.global_value as global_value

class Get_positions(Base):
    name = "sendMessage"
    def __call__(self,instrument_type):
        # if instrument_type=="digital-option":
        #     name="digital-options.get-positions"
        # elif instrument_type=="fx-option":
        #     name="trading-fx-option.get-positions"
        # else:
        #     name="get-positions"
        data = {
            "name": "portfolio.get-positions",
            "body":{
                "instrument_type":[instrument_type],
                "limit": 30,
                "offset": 0,
                "user_balance_id":int(global_value.balance_id)
                },
            "version": "4.0"
        }
        self.send_websocket_request(self.name, data)
class Get_position(Base):
    name = "sendMessage"
    def __call__(self,position_id):
        data = {
            "name":"get-position",
            "body":{
                "position_id":position_id,
                }
        }
        self.send_websocket_request(self.name, data)

class Get_position_history(Base):
    name = "sendMessage"
    def __call__(self,instrument_type):
        data = {
            "name":"portfolio.get-history-positions",
            "body":{
                "instrument_type":[instrument_type],
                # "user_id": int(global_value.SSID), # Meant to be my user id
                "user_balance_id":int(global_value.balance_id),
                "limit": 300,
                "offset":0

                },
            "version": "2.0"
        }
        self.send_websocket_request(self.name, data)
 
class Get_position_history_v2(Base):
    name = "sendMessage"
    def __call__(self,instrument_types,limit,offset,start=0,end=0):
        data = {
            "name":"portfolio.get-history-positions",
            "body":{
                "instrument_types":[instrument_types],
                "limit":limit,
                "offset":offset,
                "start":start,
                "end":end,
                "user_balance_id":int(global_value.balance_id)
                }
        }
        self.send_websocket_request(self.name, data)

class Get_digital_position(Base):
    name = "sendMessage"
    def __call__(self,position_id):
        data = {
            "name":"digital-options.get-position",
            "body":{
                "position_id":position_id,
                }
        }
        self.send_websocket_request(self.name, data)
