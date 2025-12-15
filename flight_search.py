import json
import pandas as pd
from datetime import datetime

class FlightSearch:
    """Simulates flight search API using mock_flights.json"""
    
    def __init__(self):
        # Load mock flight data to simulate API
        with open("mock_flights.json", "r") as file:
            self.flights = json.load(file)
        self.df = pd.DataFrame(self.flights)
    
    def search_flights(self, origin, destination, departure_date):
        """Search for flights - simulated using mock data"""
        # Filter by origin airport code and destination
        results = self.df[
            (self.df["from_airport_code"] == origin) & 
            (self.df["to_airport_code"] == destination) &
            (self.df["flight_date"] == departure_date)
        ]
        
        if not results.empty:
            return {
                "success": True,
                "data": results.to_dict('records')
            }
        else:
            return {
                "success": False,
                "message": "No flights found for this route and date"
            }
    
    def get_cheapest_flight(self, origin, destination):
        """Find the cheapest flight for a route - simulated"""
        # Filter by route
        route_flights = self.df[
            (self.df["from_airport_code"] == origin) & 
            (self.df["to_airport_code"] == destination)
        ]
        
        if not route_flights.empty:
            # Sort by price and get cheapest
            cheapest = route_flights.nsmallest(1, 'price')
            return {
                "success": True,
                "data": cheapest.to_dict('records')[0]
            }
        else:
            return {
                "success": False,
                "message": "No flights found for this route"
            }
    
    def search_by_city(self, from_city, to_city):
        """Search flights by city names instead of airport codes"""
        results = self.df[
            (self.df["from_city"] == from_city) & 
            (self.df["to_city"] == to_city)
        ]
        
        if not results.empty:
            return {
                "success": True,
                "count": len(results),
                "data": results.to_dict('records')
            }
        else:
            return {
                "success": False,
                "message": f"No flights found from {from_city} to {to_city}"
            }