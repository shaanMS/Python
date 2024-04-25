from geopy.geocoders import Nominatim
from geopy.distance import geodesic

# Geocoder object banayein
geolocator = Nominatim(user_agent="my_geocoder")

# Lakhimpur Kheri ka location
location = geolocator.geocode("Lakhimpur Kheri, India")

# Example 1: Lakhimpur Kheri ka latitude aur longitude print karein
print("Latitude:", location.latitude)
print("Longitude:", location.longitude)

# Example 2: Lakhimpur Kheri ka address print karein
print("Address:", location.address)

# Example 3: Lakhimpur Kheri ka raw response print karein
print("Raw Response:", location.raw)

# Example 4: Lakhimpur Kheri ke nearby places ka list print karein
nearby_places = geolocator.reverse((location.latitude, location.longitude), exactly_one=False)
print("Nearby Places:")
for place in nearby_places:
    print(place.address)

# Example 5: Lakhimpur Kheri se kisi aur jagah ki distance nikalein
target_location = geolocator.geocode("New Delhi, India")
distance = geodesic((location.latitude, location.longitude), (target_location.latitude, target_location.longitude)).kilometers
print("Distance to New Delhi:", distance, "kilometers")

# Example 6: Lakhimpur Kheri ka timezone print karein
timezone = geolocator.timezone((location.latitude, location.longitude))
print("Timezone:", timezone)

# Example 7: Lakhimpur Kheri ka elevation print karein
elevation = geolocator.elevation((location.latitude, location.longitude))
print("Elevation:", elevation.meters, "meters")

# Aur aise hi aage badhate rahiye!
