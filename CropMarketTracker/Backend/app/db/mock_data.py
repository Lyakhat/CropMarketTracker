CROPS_DATA = [
    {"emoji": "🌾", "name": "Wheat", "variety": "Sharbati", "cat": "cereal", "region": "north", "price": 2285, "change": 51, "vol": 12400, "outlook": "bull", "history": [2180, 2210, 2195, 2230, 2260, 2245, 2285]},
    {"emoji": "🍚", "name": "Rice", "variety": "Basmati", "cat": "cereal", "region": "north", "price": 3150, "change": 25, "vol": 9800, "outlook": "bull", "history": [3100, 3120, 3115, 3140, 3130, 3145, 3150]},
    {"emoji": "🌽", "name": "Maize", "variety": "Hybrid", "cat": "cereal", "region": "west", "price": 1890, "change": -21, "vol": 7600, "outlook": "bear", "history": [1950, 1930, 1940, 1920, 1910, 1900, 1890]},
    {"emoji": "🫘", "name": "Soybean", "variety": "JS-335", "cat": "oilseed", "region": "west", "price": 4620, "change": 143, "vol": 6200, "outlook": "bull", "history": [4400, 4450, 4480, 4520, 4550, 4590, 4620]},
    {"emoji": "🟤", "name": "Mustard", "variety": "Bold", "cat": "oilseed", "region": "north", "price": 5400, "change": 72, "vol": 5100, "outlook": "bull", "history": [5300, 5320, 5340, 5360, 5370, 5385, 5400]},
    {"emoji": "🌿", "name": "Chana Dal", "variety": "Desi", "cat": "pulse", "region": "north", "price": 9800, "change": -180, "vol": 3800, "outlook": "bear", "history": [10100, 10050, 10000, 9950, 9900, 9850, 9800]},
    {"emoji": "🌱", "name": "Tur Dal", "variety": "Red", "cat": "pulse", "region": "south", "price": 8950, "change": 90, "vol": 2900, "outlook": "bull", "history": [8800, 8830, 8860, 8890, 8920, 8935, 8950]},
    {"emoji": "⬜", "name": "Cotton", "variety": "Shankar-6", "cat": "oilseed", "region": "west", "price": 7200, "change": -95, "vol": 4400, "outlook": "bear", "history": [7400, 7350, 7330, 7300, 7280, 7240, 7200]},
    {"emoji": "🟡", "name": "Groundnut", "variety": "Bold", "cat": "oilseed", "region": "south", "price": 6500, "change": 60, "vol": 3600, "outlook": "neutral", "history": [6400, 6420, 6440, 6460, 6470, 6485, 6500]},
    {"emoji": "🎍", "name": "Sugarcane", "variety": "CO-238", "cat": "cereal", "region": "west", "price": 3800, "change": 35, "vol": 15000, "outlook": "neutral", "history": [3750, 3760, 3770, 3780, 3785, 3795, 3800]},
]

NEWS_DATA = [
    {"id": 1, "emoji": "📈", "type": "g", "headline": "Soybean prices surge 3.2% on strong export demand from China; analysts eye further upside as monsoon worries ease", "time": "2h ago", "tag": "Oilseeds"},
    {"id": 2, "emoji": "🌧️", "type": "b", "headline": "Unseasonal rains in Maharashtra pose risk to cotton and onion yields — harvest delays expected this season", "time": "4h ago", "tag": "Weather"},
    {"id": 3, "emoji": "⚠️", "type": "r", "headline": "Chana Dal slips below ₹10,000 as government releases buffer stocks into open markets nationwide", "time": "6h ago", "tag": "Pulses"},
    {"id": 4, "emoji": "📋", "type": "y", "headline": "Govt revises MSP for Wheat upward by ₹125/quintal for Rabi 2025–26; farmers across Punjab and Haryana to benefit", "time": "Yesterday", "tag": "Policy"},
    {"id": 5, "emoji": "🚛", "type": "g", "headline": "Better road connectivity in Eastern UP boosts wheat mandi arrivals by 18% week-on-week", "time": "Yesterday", "tag": "Logistics"},
]

ALERTS_DATA = [
    {"id": 1, "type": "r", "headline": "Chana Dal dropped below ₹10,000 — your alert was triggered!", "time": "6 hours ago", "emoji": "🔔", "tag": "Alert"},
    {"id": 2, "type": "g", "headline": "Tomato crossed your ₹3,000 target — up 29% this week.", "time": "1 day ago", "emoji": "🔔", "tag": "Alert"},
    {"id": 3, "type": "y", "headline": "Wheat MSP revision: New MSP set at ₹2,425/quintal.", "time": "2 days ago", "emoji": "🔔", "tag": "Alert"},
]

WEATHER_DATA = [
    {"region": "Punjab", "emoji": "☀️", "temp": "28°C", "description": "Clear & Sunny", "type": "pos", "impact": "Good for harvesting"},
    {"region": "Maharashtra", "emoji": "🌧️", "temp": "22°C", "description": "Heavy Rains", "type": "neg", "impact": "Risk to cotton crop"},
    {"region": "Rajasthan", "emoji": "🌤️", "temp": "34°C", "description": "Partly Cloudy", "type": "neu", "impact": "Normal conditions"},
    {"region": "Tamil Nadu", "emoji": "⛈️", "temp": "26°C", "description": "Thunderstorms", "type": "neg", "impact": "Disrupts logistics"},
    {"region": "Uttar Pradesh", "emoji": "🌥️", "temp": "24°C", "description": "Overcast", "type": "pos", "impact": "Good soil moisture"},
]
