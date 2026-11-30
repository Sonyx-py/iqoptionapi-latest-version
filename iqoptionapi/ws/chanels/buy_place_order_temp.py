
import datetime
import time
from iqoptionapi.ws.chanels.base import Base
import iqoptionapi.global_value as global_value
from iqoptionapi.constants import ACTIVES,CRYPTO,FOREX,CFD
import random
from pprint import pprint
#work for forex digit cfd(stock)

crypto =CRYPTO
forex = FOREX
cfd = CFD

def identify_market(instrument_id:str,amount, stop_lose_kind, stop_lose_value, take_profit_kind,take_profit_value,name_prefix):
    '''
        This basically looks for the right market type for the instument looking at the list I made earlier
    '''
    # print('The id we want to buy is', instrument_id)
    if instrument_id in crypto: # This is letting us know that we are in the crypto session
        instrument_id_prefix = 'mcrpt'
        name_prefix +='crypto'

    elif instrument_id in forex:
        instrument_id_prefix = 'mf'
        name_prefix+='forex'
        amount= int(amount*100_000)

    elif instrument_id in cfd:
        instrument_id_prefix = 'mcfd'
        name_prefix+='cfd'

    if stop_lose_kind=='price':
        stop_loss = {
            'type': "price",
            'value': str(stop_lose_value)
        }
    elif stop_lose_kind=='pnl':
        value = str(round(amount*(float(stop_lose_value)/100),3))
        stop_loss = {
            'type': "pnl",
            "value": "-"+value
        }
    else:
        stop_loss= None

    if take_profit_kind=='price':
        take_profit = {
            'type': "price",
            'value': str(take_profit_value)
        }
    else:
        take_profit = None

    return instrument_id_prefix,name_prefix, amount, stop_loss, take_profit, name_prefix


class Buy_place_order_temp(Base): # this is the point where this code breaks down
    name = "sendMessage"
    def __call__(self,
                instrument_type,instrument_id,
                side,amount,leverage,
                limit_price,

                stop_lose_kind,stop_lose_value,
                take_profit_kind,take_profit_value,

                use_trail_stop,auto_margin_call,
                use_token_for_commission):
        name_prefix = 'marginal-'
        id_of_instrument = ACTIVES[instrument_id]

        instrument_id_prefix,name_prefix, amount, stop_loss, take_profit, name_prefix = identify_market(
            instrument_id,amount,
            stop_lose_kind,stop_lose_value,
            take_profit_kind,take_profit_value,name_prefix
        )

        # this is my modified version, original version can be redownloaded from github or got to iqoption traderoom on web and inspect and navigate to socket -> websocket to correct the
        # any inefficiencies
        data = {
			"name": f"{name_prefix}.place-market-order",
			"version":"1.0",
			"body":{
				"margin":str(amount),#money you want buy/sell # it has been changed from amount to buy
				"instrument_active_id":int(id_of_instrument),
				"instrument_id":f'{instrument_id_prefix}.{id_of_instrument}',
                "is_margin_isolated":True,
                "keep_position_open": False,
				"side":str(side),#"buy"/"sell"
				"leverage":str(leverage),
                "stop_loss": stop_loss,
                # "take_profit": take_profit,
				"user_balance_id":int(global_value.balance_id),

            # "is_margin_isolated": True,
            # "keep_position_open":False/
                # "use_trail_stop":bool(use_trail_stop)
				}
			}
        pprint(data)

        self.send_websocket_request(self.name,data)
