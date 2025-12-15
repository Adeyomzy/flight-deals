"""Flight Deals Tracker - Main Application"""

from data_manager import DataManager
from flight_data import FlightData
from flight_search import FlightSearch
from notification_manager import NotificationManager
import os
from dotenv import load_dotenv
import sys
import io
sys.stdout =io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
load_dotenv()

def main():
    print("\n🛫 FLIGHT DEALS TRACKER STARTING...\n")
    
    # Initialize all managers
    flight_data = FlightData()
    notification_manager = NotificationManager()
    
    # Define your price threshold for deals
    DEAL_PRICE_THRESHOLD = 45000  # Flights under ₦45,000
    
    print("📊 Loading flight data...\n")
    
    # Get all cheap flights under threshold
    cheap_flights = flight_data.get_cheap_flights(DEAL_PRICE_THRESHOLD)
    
    if not cheap_flights:
        print(f"No flights found under ₦{DEAL_PRICE_THRESHOLD:,}")
        return
    
    print(f"✓ Found {len(cheap_flights)} deals under ₦{DEAL_PRICE_THRESHOLD:,}\n")
    
    # Display all deals
    for flight in cheap_flights:
        notification_manager.print_flight_deal(flight)
    
    # Optional: Send email notifications
    recipient_email = os.getenv("RECIPIENT_EMAIL")
    if recipient_email:
        print(f"\n📧 Sending email notifications to {recipient_email}...\n")
        for flight in cheap_flights[:5]:  # Send only top 5 deals
            notification_manager.send_flight_deal_notification(flight, recipient_email)
    
    # Example: Search specific routes
    print("\n🔍 POPULAR ROUTES:\n")
    lagos_to_abuja = flight_data.get_flights_by_route("Lagos", "Abuja")
    if lagos_to_abuja:
        print(f"Lagos → Abuja: {len(lagos_to_abuja)} flights")
        cheapest = min(lagos_to_abuja, key=lambda x: x['price'])
        print(f"  Cheapest: ₦{cheapest['price']:,} on {cheapest['flight_date']}")
    
    print("\n✅ FLIGHT DEALS TRACKER COMPLETE!\n")

if __name__ == "__main__":
    main()    

