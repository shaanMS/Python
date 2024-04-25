from geopy.geocoders import Nominatim
from geopy.distance import geodesic
from geopy.exc import GeocoderTimedOut

# Geocoder object banayein
geolocator = Nominatim(user_agent="my_geocoder")

# Lakhimpur Kheri ka location
location = geolocator.geocode("Lakhimpur Kheri, India")

# Example 1: Lakhimpur Kheri ke pincode ka pata lagayein
if location.raw.get('address', {}).get('postcode'):
    print("Pincode:", location.raw['address']['postcode'])
else:
    print("Pincode not found.")

# Example 2: Lakhimpur Kheri ke alag-alag places ke baare mein jaankari prapt karein
query = "restaurant"
places = geolocator.geocode(query, exactly_one=False, bounded=True, viewbox=(
    (location.raw['boundingbox'][0], location.raw['boundingbox'][2]),
    (location.raw['boundingbox'][1], location.raw['boundingbox'][3])
))
print(f"{query} near Lakhimpur Kheri:")
for place in places:
    print(place.address)

# Example 3: Lakhimpur Kheri se kisi aur jagah ki approximate samay ki calculation karein
target_location = geolocator.geocode("Delhi, India")
if target_location:
    distance = geodesic((location.latitude, location.longitude), (target_location.latitude, target_location.longitude)).kilometers
    average_speed = 60  # kilometers per hour
    approximate_time_hours = distance / average_speed
    print("Approximate time to Delhi:", approximate_time_hours, "hours")

# Example 4: Lakhimpur Kheri se kisi aur jagah ki driving directions prapt karein
try:
    target_location = geolocator.geocode("Lucknow, India")
    if target_location:
        directions = geolocator.directions((location.latitude, location.longitude), (target_location.latitude, target_location.longitude))
        print("Driving directions to Lucknow:")
        for step in directions:
            print(step)
except GeocoderTimedOut as e:
    print("Error: Geocoder Timed Out")

# Example 5: Lakhimpur Kheri ke kisi bhi location ka address aur coordinates prapt karein
query = "Lakhimpur Sports Stadium"
place = geolocator.geocode(query)
if place:
    print(f"Address of {query}: {place.address}")
    print(f"Coordinates of {query}: ({place.latitude}, {place.longitude})")

# Aur aise hi aage badhate rahiye!
