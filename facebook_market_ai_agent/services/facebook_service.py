from services.base_http_client import BaseHTTPClient
from dotenv import load_dotenv 
import os 

load_dotenv()

class FacebookService:
	def __init__(self):
		self.client = BaseHTTPClient(os.environ["SERP_BASE_URL"])
		self.apiKey = os.environ["SERP_API_KEY"]
		self.productsMap = {}
	
	def _handleError(self, message : str):
		print("Error", message)
		return {
			"status": "error",
			"message": message
		}
	
	def searchMarketplaceForProducts(self, query : str, location: str):
		try:
			qpParams = {
				"q": query,
				"api_key": self.apiKey,
				"engine": "facebook_marketplace",
				"location": location
			}
			response = self.client.getCall(endpoint = "search", qpParams = qpParams)
			mainKey = "organic_results"
			mapKey = "listing_id"
			results = []
			keys = ["title", "price", "listing_id"]
			if mainKey in response:
				organicResults = response[mainKey]
				for organicResult in organicResults:
					obj = {}
					for key in keys:
						if key in organicResult:
							obj[key] = organicResult[key]
					results.append(obj)
					if mapKey in organicResult:
						self.productsMap[organicResult[mapKey]] = organicResult 
			return results 
		except Exception as e:
			return self._handleError(str(e))

	def getProductDetails(self, listingId : str):
		if listingId in self.productsMap:
			return self.productsMap[listingId]
		return self._handleError(f"{productId} in cached products")
	
	def getFacebookProfile(self, profileId : str):
		try:
			qpParams = {
				"engine": "facebook_profile",
				"api_key": self.apiKey,
				"profile_id": profileId
			}
			response = self.client.getCall(endpoint = "search", qpParams = qpParams)
			mainKey = "profile_results"
			results = {}
			if mainKey in response:
				results = response[mainKey]
			return results
		except Exception as e:
			return self._handleError(str(e))


