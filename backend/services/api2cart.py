import requests
from config import Config

class API2CartService:
    """Service for API2Cart - Marketplace integration"""
    
    def __init__(self):
        self.api_key = Config.API2CART_API_KEY
        self.base_url = Config.API2CART_BASE_URL
    
    def create_store_connection(self, marketplace, store_key, seller_credentials):
        """
        Create a connection to a marketplace store
        
        Args:
            marketplace: Marketplace name (flipkart, amazon, meesho)
            store_key: Unique identifier for this store
            seller_credentials: Seller's marketplace credentials
            
        Returns:
            dict: Connection status
        """
        try:
            url = f"{self.base_url}/cart.create.json"
            
            params = {
                "api_key": self.api_key,
                "cart_id": marketplace.lower(),
                "store_key": store_key,
                **seller_credentials
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            return {
                "success": data.get("return_code") == 0,
                "store_key": store_key,
                "message": data.get("return_message", "Store connected successfully")
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"API2Cart connection error: {str(e)}"
            }
    
    def publish_product(self, store_key, product_data):
        """
        Publish a product to marketplace
        
        Args:
            store_key: Store identifier
            product_data: Product information (title, description, price, image, etc.)
            
        Returns:
            dict: Published product details
        """
        try:
            url = f"{self.base_url}/product.add.json"
            
            params = {
                "api_key": self.api_key,
                "store_key": store_key,
                "name": product_data.get("title"),
                "description": product_data.get("description"),
                "price": product_data.get("price"),
                "quantity": product_data.get("quantity", 1),
                "model": product_data.get("sku", ""),
                "category_id": product_data.get("category_id", ""),
            }
            
            # Add images
            if product_data.get("images"):
                params["images"] = product_data["images"]
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if data.get("return_code") == 0:
                return {
                    "success": True,
                    "product_id": data.get("result", {}).get("product_id"),
                    "product_url": data.get("result", {}).get("product_url", ""),
                    "message": "Product published successfully"
                }
            else:
                return {
                    "success": False,
                    "error": data.get("return_message", "Failed to publish product")
                }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"API2Cart publish error: {str(e)}"
            }
    
    def sync_orders(self, store_key, params=None):
        """
        Sync orders from marketplace
        
        Args:
            store_key: Store identifier
            params: Optional filters (date range, status, etc.)
            
        Returns:
            dict: List of orders
        """
        try:
            url = f"{self.base_url}/order.list.json"
            
            request_params = {
                "api_key": self.api_key,
                "store_key": store_key,
                "params": "force_all"
            }
            
            if params:
                request_params.update(params)
            
            response = requests.get(url, params=request_params)
            data = response.json()
            
            if data.get("return_code") == 0:
                return {
                    "success": True,
                    "orders": data.get("result", {}).get("order", []),
                    "count": data.get("result", {}).get("orders_count", 0)
                }
            else:
                return {
                    "success": False,
                    "error": data.get("return_message", "Failed to sync orders")
                }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"API2Cart sync error: {str(e)}"
            }
    
    def update_order_status(self, store_key, order_id, status):
        """
        Update order status (accept/reject/ship)
        
        Args:
            store_key: Store identifier
            order_id: Order ID
            status: New status
            
        Returns:
            dict: Update status
        """
        try:
            url = f"{self.base_url}/order.update.json"
            
            params = {
                "api_key": self.api_key,
                "store_key": store_key,
                "id": order_id,
                "status": status
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            return {
                "success": data.get("return_code") == 0,
                "message": data.get("return_message", "Order updated successfully")
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"API2Cart update error: {str(e)}"
            }
    
    def get_product_info(self, store_key, product_id):
        """
        Get product information from marketplace
        
        Args:
            store_key: Store identifier
            product_id: Product ID
            
        Returns:
            dict: Product details
        """
        try:
            url = f"{self.base_url}/product.info.json"
            
            params = {
                "api_key": self.api_key,
                "store_key": store_key,
                "id": product_id
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if data.get("return_code") == 0:
                return {
                    "success": True,
                    "product": data.get("result")
                }
            else:
                return {
                    "success": False,
                    "error": data.get("return_message")
                }
        
        except Exception as e:
            return {
                "success": False,
                "error": f"API2Cart get product error: {str(e)}"
            }
