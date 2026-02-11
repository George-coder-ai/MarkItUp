import requests
from config import Config

class PhotoRoomService:
    """Service for PhotoRoom API - Background removal"""
    
    def __init__(self):
        self.api_key = Config.PHOTOROOM_API_KEY
        self.base_url = Config.PHOTOROOM_BASE_URL
    
    def remove_background(self, image_path):
        """
        Remove background from product image
        
        Args:
            image_path: Path to the image file
            
        Returns:
            dict: Response with processed image URL or error
        """
        try:
            url = f"{self.base_url}/segment"
            
            headers = {
                "x-api-key": self.api_key
            }
            
            with open(image_path, 'rb') as image_file:
                files = {
                    'image_file': image_file
                }
                
                data = {
                    'format': 'png',
                    'bg_color': 'white'  # White background for product photos
                }
                
                response = requests.post(url, headers=headers, files=files, data=data)
                
                if response.status_code == 200:
                    # Save the processed image
                    output_path = image_path.replace('.', '_processed.')
                    with open(output_path, 'wb') as f:
                        f.write(response.content)
                    
                    return {
                        "success": True,
                        "processed_image_path": output_path,
                        "message": "Background removed successfully"
                    }
                else:
                    return {
                        "success": False,
                        "error": f"PhotoRoom API error: {response.status_code}",
                        "details": response.text
                    }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"PhotoRoom service error: {str(e)}"
            }
    
    def enhance_product_image(self, image_path):
        """
        Enhance product image with PhotoRoom
        
        Args:
            image_path: Path to the image file
            
        Returns:
            dict: Response with enhanced image
        """
        # First remove background
        result = self.remove_background(image_path)
        
        if result.get("success"):
            return result
        else:
            return result
