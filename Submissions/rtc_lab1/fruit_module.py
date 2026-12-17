# -*- coding: utf-8 -*-
"""
Fruit class from zybo_tut15.py, used as module in zybo_tut16.py
"""

class Fruit():
    # --- constructor -------
    def __init__(self,fruit_type,fruit_size,number_of_fruits):
        self.fruit_type       = fruit_type
        self.fruit_size       = fruit_size
        self.number_of_fruits = number_of_fruits

    # --- class method ---
    def get_price(self, seasonal_prices):
        seasonal_value = seasonal_prices[self.fruit_type]
        total_price = self.fruit_size*self.number_of_fruits*seasonal_value
        return total_price

    # --- class method ---
    def get_weight(self):
        total_weight = self.fruit_size*self.number_of_fruits
        return total_weight
