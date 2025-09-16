def get_text_to_image_api_client(api_key):
    import requests

    class TextToImageAPIClient:
        def __init__(self, api_key):
            self.api_key = api_key
            self.base_url = "https://api.example.com/generate"  # Replace with actual API endpoint

        def generate_image(self, prompt):
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            data = {
                "prompt": prompt,
                "num_images": 1  # Adjust as needed
            }
            response = requests.post(self.base_url, headers=headers, json=data)
            if response.status_code == 200:
                return response.json()  # Assuming the API returns JSON with image URLs
            else:
                raise Exception(f"Error generating image: {response.status_code} - {response.text}")

    return TextToImageAPIClient(api_key)