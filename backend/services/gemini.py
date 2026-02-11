import google.generativeai as genai
from config import Config

class GeminiService:
    """Service for Google Gemini AI - Product description generation"""
    
    def __init__(self):
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
    
    def generate_product_descriptions(self, voice_text, category="general"):
        """
        Generate 4 SEO-optimized product descriptions from voice input
        
        Args:
            voice_text: Transcribed text from seller's voice
            category: Product category (clothing, jewellery, etc.)
            
        Returns:
            dict: 4 different product descriptions
        """
        try:
            prompt = f"""
You are an expert e-commerce copywriter specializing in Indian marketplaces like Flipkart, Ajio, and Myntra.

A seller has described their product in their own words: "{voice_text}"

Product Category: {category}

Generate 4 DIFFERENT SEO-optimized product descriptions suitable for Indian e-commerce marketplaces. Each description should:

1. Be professional and compelling
2. Include relevant keywords for SEO
3. Highlight key features and benefits
4. Be suitable for Indian customers
5. Follow marketplace guidelines
6. Be between 100-150 words

Format your response as JSON with keys: description1, description2, description3, description4

Example format:
{{
  "description1": "...",
  "description2": "...",
  "description3": "...",
  "description4": "..."
}}
"""
            
            response = self.model.generate_content(prompt)
            
            # Try to parse JSON from response
            import json
            try:
                # Extract JSON from response
                text = response.text
                # Find JSON object in the response
                start = text.find('{')
                end = text.rfind('}') + 1
                json_str = text[start:end]
                descriptions = json.loads(json_str)
                
                return {
                    "success": True,
                    "descriptions": [
                        descriptions.get("description1", ""),
                        descriptions.get("description2", ""),
                        descriptions.get("description3", ""),
                        descriptions.get("description4", "")
                    ],
                    "original_text": voice_text
                }
            except:
                # Fallback: split response into 4 parts
                text = response.text
                parts = text.split('\n\n')
                descriptions = [p.strip() for p in parts if p.strip()][:4]
                
                # Ensure we have 4 descriptions
                while len(descriptions) < 4:
                    descriptions.append(f"Premium {category} product. {voice_text}")
                
                return {
                    "success": True,
                    "descriptions": descriptions[:4],
                    "original_text": voice_text
                }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"Gemini API error: {str(e)}"
            }
    
    def optimize_description(self, description, marketplace="flipkart"):
        """
        Optimize a description for a specific marketplace
        
        Args:
            description: Product description
            marketplace: Target marketplace (flipkart, ajio, myntra)
            
        Returns:
            dict: Optimized description
        """
        try:
            prompt = f"""
Optimize this product description for {marketplace.upper()} marketplace in India:

"{description}"

Make it more compelling, SEO-friendly, and compliant with {marketplace} guidelines.
Keep it between 100-150 words.
"""
            
            response = self.model.generate_content(prompt)
            
            return {
                "success": True,
                "optimized_description": response.text.strip()
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"Gemini optimization error: {str(e)}"
            }
