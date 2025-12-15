import json
import pandas as pd

class FlightData:
    """Handles flight data from mock JSON file"""
    
    def __init__(self):
        with open("mock_flights.json", "r") as data_file:
            self.data = json.load(data_file)
            self.df = pd.DataFrame(self.data)
    
    def get_all_flights(self):
        """Return all flights as DataFrame"""
        return self.df
    
    def get_flights_by_date(self, date):
        """Get flights for a specific date"""
        filtered = self.df[self.df["flight_date"] == date]
        return filtered.to_dict('records')
    
    def get_flights_by_city(self, from_city=None, to_city=None):
        """Filter flights by departure and/or arrival city"""
        df = self.df.copy()
        if from_city:
            df = df[df["from_city"] == from_city]
        if to_city:
            df = df[df["to_city"] == to_city]
        return df.to_dict('records')
    
    def get_cheap_flights(self, max_price):
        """Find flights under a specific price"""
        cheap = self.df[self.df["price"] <= max_price]
        return cheap.to_dict('records')
    
    def get_flights_by_route(self, from_city, to_city):
        """Get all flights for a specific route"""
        route = self.df[
            (self.df["from_city"] == from_city) & 
            (self.df["to_city"] == to_city)
        ]
        return route.to_dict('records')
