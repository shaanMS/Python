from geopy.geocoders import Nominatim

# Geocoder object banayein
geolocator = Nominatim(user_agent="my_geocoder")

# Lakhimpur Kheri ke alag-alag locations
locations = [
    "Ashok Nagar, Lakhimpur Kheri",
    "Bijua, Lakhimpur Kheri",
    "Chuknagar, Lakhimpur Kheri",
    "Dhaurahra, Lakhimpur Kheri",
    "Gola Gokaran Nath, Lakhimpur Kheri",
    "Hargaon, Lakhimpur Kheri",
    "Isanagar, Lakhimpur Kheri",
    "Jalalabad, Lakhimpur Kheri",
    "Kheri, Lakhimpur Kheri",
    "Laharpur, Lakhimpur Kheri",
    "Mailani, Lakhimpur Kheri",
    "Mitauli, Lakhimpur Kheri",
    "Nighasan, Lakhimpur Kheri",
    "Palia Kalan, Lakhimpur Kheri",
    "Pasgawan, Lakhimpur Kheri",
    "Pipri, Lakhimpur Kheri",
    "Ramkola, Lakhimpur Kheri",
    "Sahajanwa, Lakhimpur Kheri",
    "Sohramau, Lakhimpur Kheri",
    "Thara, Lakhimpur Kheri",
    "Utraula, Lakhimpur Kheri",
    "Wazirganj, Lakhimpur Kheri",
    "Airwa, Lakhimpur Kheri",
    "Banbirpur, Lakhimpur Kheri",
    "Charama, Lakhimpur Kheri",
    "Dhammapur, Lakhimpur Kheri",
    "Firozpur, Lakhimpur Kheri",
    "Gadai Purwa, Lakhimpur Kheri",
    "Haidar Nagar, Lakhimpur Kheri",
    "Ibrahimpur, Lakhimpur Kheri",
    "Jatpura, Lakhimpur Kheri",
    "Kachhla, Lakhimpur Kheri",
    "Lamua, Lakhimpur Kheri",
    "Mahendra Nagar, Lakhimpur Kheri",
    "Nanpara, Lakhimpur Kheri",
    "Oel Dhakwa, Lakhimpur Kheri",
    "Paisar, Lakhimpur Kheri",
    "Paruiya, Lakhimpur Kheri",
    "Pichhori, Lakhimpur Kheri",
    "Rampur, Lakhimpur Kheri",
    "Sakara, Lakhimpur Kheri",
    "Tera Nagar, Lakhimpur Kheri",
    "Tikora, Lakhimpur Kheri",
    "Udaypur, Lakhimpur Kheri",
    "Vaibhav Nagar, Lakhimpur Kheri",
    "Yogipur, Lakhimpur Kheri",
    "Zarif Nagar, Lakhimpur Kheri"
]

# Har location ka coordinates print karein
for location_name in locations:
    try:
        location = geolocator.geocode(location_name)
        print(f"{location_name}: {location.latitude}, {location.longitude}")
    except AttributeError:
        print(f"Coordinates for {location_name} could not be retrieved.")