# ✈️ Flight Deals Tracker

A Python application that tracks and notifies you about cheap flight deals from Nigerian cities.

## 🚀 Features

- **Mock Flight Data**: Uses 50 pre-generated Nigerian domestic flights for testing
- **Price Filtering**: Find flights under your specified budget
- **Route Search**: Search flights by city or specific routes
- **Email Notifications**: Get email alerts for great deals (optional)
- **Console Display**: Beautiful formatted output in terminal
- **Google Sheets Integration**: Sync with Google Sheets for user data
- **API Ready**: Travelpayouts API integration for real flight data

## 📋 Requirements

```bash
pip install pandas python-dotenv requests
```

## ⚙️ Setup

1. **Configure Environment Variables**
   
   Edit `.env` file:
   ```env
   # Google Sheets (if using)
   GOOGLE_SHEET_API=your_api_key
   GOOGLE_SHEET_API_LINK=your_sheety_link
   
   # Travelpayouts API (for real flight data)
   TRAVELPAYOUTS_API_KEY=your_api_key
   
   # Email Notifications (optional)
   MY_EMAIL=your_email@gmail.com
   MY_EMAIL_PASSWORD=your_app_password
   RECIPIENT_EMAIL=recipient@example.com
   ```

2. **Run the Application**
   ```bash
   python main.py
   ```

## 📁 Project Structure

- `main.py` - Main application entry point
- `flight_data.py` - Handles reading and filtering mock flight data
- `flight_search.py` - Travelpayouts API integration
- `notification_manager.py` - Email and console notifications
- `data_manager.py` - Google Sheets integration
- `mock_flights.json` - 50 sample Nigerian domestic flights

## 🎯 Usage Examples

### Find Cheap Flights
```python
flight_data = FlightData()
cheap_flights = flight_data.get_cheap_flights(45000)  # Under ₦45,000
```

### Search Specific Routes
```python
lagos_to_abuja = flight_data.get_flights_by_route("Lagos", "Abuja")
```

### Get Flights by Date
```python
flights = flight_data.get_flights_by_date("2026-01-23")
```

### Send Notifications
```python
notification_manager = NotificationManager()
notification_manager.print_flight_deal(flight)
notification_manager.send_flight_deal_notification(flight, "user@email.com")
```

## 🛠️ Customization

- **Change Price Threshold**: Edit `DEAL_PRICE_THRESHOLD` in `main.py`
- **Add More Cities**: Update `mock_flights.json` with more flight data
- **Modify Email Template**: Edit HTML template in `notification_manager.py`

## 📊 Mock Data

The `mock_flights.json` includes:
- **Cities**: Lagos, Abuja, Port Harcourt, Benin
- **Price Range**: ₦30,000 - ₦80,000
- **Dates**: Next 60 days from Dec 15, 2025
- **50 Flight Records** with full details

## 🔐 Security Notes

- Never commit `.env` file to version control
- Use app-specific passwords for email (not your main password)
- Keep API keys private

## 📝 License

MIT License - Feel free to use for your projects!

