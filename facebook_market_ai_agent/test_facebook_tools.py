from tools.facebook_tools import searchMarketplaceForProducts, getMarketplaceProductDetails, getFacebookProfileDetails
import json 
from typing import Dict 

def writeFile(fileName : str, data : Dict):
	with open(fileName, "w") as f:
		f.write(json.dumps(data))
	print(f"Writing data to {fileName}")


if __name__ == "__main__":
	products = searchMarketplaceForProducts("iphone", location = "Bengaluru, Karnataka, India")
	writeFile("test_products_search.json", products)
	if len(products) > 0 and "listing_id" in products[0]:
		product = getMarketplaceProductDetails(products[0]["listing_id"])
		writeFile("test_product_details.json", product)
		if "seller" in product and "id" in product["seller"]:
			writeFile("test_profile_details.json", getFacebookProfileDetails(profileId = product["seller"]["id"]))
		
