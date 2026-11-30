import datetime
import time
from iqoptionapi.ws.chanels.base import Base


class Get_order(Base):
    name = "sendMessage"
    def __call__(self,order_id):
        # gets it based on order_id
        # we can also get all open trades using 
        # {name: "portfolio.get-orders", version: "2.0", body: {user_balance_id: 535340892, kind: "deferred"}}

        # for_getting_particularinput = {
        #     "body": {user_balance_id: 535340891, kind: "deferred", instrument_types: ["marginal-forex"]},# marginal-crypto
            
        #     "name":"portfolio.get-orders",
        #     "version": "2.0"
        # }

        # might need to open the exact order then look at the request made
        
        data = {
            "name":"get-order",
            "body":{
                "order_id":int(order_id)
                }
        }
        self.send_websocket_request(self.name, data)
 


#{"name":"sendMessage","request_id":"140","msg":{"name":"get-order","version":"1.0","body":{"order_id":664130181}}}