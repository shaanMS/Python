from geopy.geocoders import Nominatim

# Geocoder object banayein
geolocator = Nominatim(user_agent="my_geocoder")

# Lakhimpur Kheri ka location
location = geolocator.geocode("Lakhimpur Kheri, India")

# Example: Lakhimpur Kheri ke alag-alag market ke baare mein jaankari prapt karein
query = "market"
places = geolocator.geocode(query, exactly_one=False, bounded=True, viewbox=(
    (location.raw['boundingbox'][0], location.raw['boundingbox'][2]),
    (location.raw['boundingbox'][1], location.raw['boundingbox'][3])
))
print(f"{query} near Lakhimpur Kheri:")
for place in places:
    print(place.address)
