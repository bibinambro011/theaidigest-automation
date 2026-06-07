import os
import requests
from dotenv import load_dotenv

# Load .env file
load_dotenv()

PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
IG_USER_ID = os.getenv("IG_USER_ID")

if not PAGE_ACCESS_TOKEN:
    raise ValueError("PAGE_ACCESS_TOKEN not found in .env")

if not IG_USER_ID:
    raise ValueError("IG_USER_ID not found in .env")

BASE_URL = "https://graph.facebook.com/v25.0"


def create_media_container(image_url: str, caption: str) -> str:
    """Step 1: Upload image and caption to create a media container."""
    url = f"{BASE_URL}/{IG_USER_ID}/media"
    payload = {
        "image_url": image_url,
        "caption": caption,
        "access_token": PAGE_ACCESS_TOKEN,
    }
    response = requests.post(url, data=payload)
    result = response.json()

    if "id" in result:
        print(f"✅ Media container created: {result['id']}")
        return result["id"]
    else:
        print(f"❌ Error creating container: {result}")
        return None


def publish_media(creation_id: str) -> str:
    """Step 2: Publish the media container to Instagram."""
    url = f"{BASE_URL}/{IG_USER_ID}/media_publish"
    payload = {
        "creation_id": creation_id,
        "access_token": PAGE_ACCESS_TOKEN,
    }
    response = requests.post(url, data=payload)
    result = response.json()

    if "id" in result:
        print(f"✅ Post published! Post ID: {result['id']}")
        return result["id"]
    else:
        print(f"❌ Error publishing: {result}")
        return None


def get_recent_posts() -> None:
    """Optional: Verify by fetching recent posts."""
    url = f"{BASE_URL}/{IG_USER_ID}/media"
    params = {
        "fields": "id,caption,timestamp,permalink",
        "access_token": PAGE_ACCESS_TOKEN,
    }
    response = requests.get(url, params=params)
    result = response.json()

    print("\n📸 Recent posts:")
    for post in result.get("data", []):
        print(f"  - {post.get('timestamp')} | {post.get('permalink')}")
        print(f"    Caption: {post.get('caption', '')[:60]}...")


if __name__ == "__main__":
    # Test image — must be a publicly accessible URL
    TEST_IMAGE_URL = "https://picsum.photos/1080/1080.jpg"
    TEST_CAPTION = """🤖 AI News Digest — Test Post

This is an automated test post from TheAIDigest pipeline.

#AI #ArtificialIntelligence #AINews #TheAIDigest"""

    print("🚀 Starting Instagram post test...\n")

    # Step 1: Create media container
    container_id = create_media_container(TEST_IMAGE_URL, TEST_CAPTION)

    if container_id:
        # Step 2: Publish
        post_id = publish_media(container_id)

        if post_id:
            print("\n🎉 Success! Post is live on @thea.idigest")
            # Step 3: Verify
            get_recent_posts()