import gdata.youtube.service

# Create a YouTube service
service = gdata.youtube.service.YouTubeService()

# Define the feed URL (e.g., most viewed videos)
feed_url = 'http://gdata.youtube.com/feeds/api/standardfeeds/most_viewed?v=2'
feed = service.GetYouTubeVideoFeed(feed_url)

# Pick the most viewed video as a sample entry
entry = feed.entry[0]

# Get the URL of the default thumbnail (usually the first one in the list)
thumbnail_url = entry.media.thumbnail[0].url

print(f"The default thumbnail URL: {thumbnail_url}")
