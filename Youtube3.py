from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

def scrape_youtube_comments(video_url):
    # Initialize the Edge WebDriver
    driver = webdriver.Edge(executable_path="PATH_TO_MICROSOFT_EDGE_WEBDRIVER")
    
    # Open the YouTube video page
    driver.get(video_url)
    
    # Scroll down to load more comments (adjust the range based on the number of comments you want to load)
    for _ in range(10):
        driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
        time.sleep(2)  # Adjust the sleep time based on your internet speed and the page load speed
    
    # Extract comments, names, times, and likes
    comments = driver.find_elements(By.CSS_SELECTOR, "#content-text")
    authors = driver.find_elements(By.CSS_SELECTOR, "#author-text")
    times = driver.find_elements(By.CSS_SELECTOR, "#header-author > yt-formatted-string > a")
    likes = driver.find_elements(By.CSS_SELECTOR, "#vote-count-middle")
    
    # Print comments along with additional information
    for i in range(len(comments)):
        comment = comments[i].text
        author = authors[i].text
        time_ = times[i].get_attribute("title") if i < len(times) else "Unknown"
        like = likes[i].text if i < len(likes) else "0"
        print(f"Comment by {author} at {time_} (Likes: {like}): {comment}")
    
    # Close the WebDriver
    driver.quit()

# Example usage
video_url = "https://www.youtube.com/watch?v=BNl3R8PagJg&pp=ygUvYWdyaWN1bHR1cmUgaW4gdXAgLCBzb2lsLCB3ZWF0aGVyICxldGMgZGV0YWlscyA%3D"  # Example YouTube video URL
scrape_youtube_comments(video_url)
