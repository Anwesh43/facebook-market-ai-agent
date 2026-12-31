from services.facebook_service import FacebookService 

fs = FacebookService()

def searchMarketplaceForProducts(query: str, location: str):
	print(f"Calling searchMarketplaceForProducts for {query} and {location}")
	return fs.searchMarketplaceForProducts(query = query, location = location)

def getMarketplaceProductDetails(listingId : str):
	print(f"Calling getMarketplaceProductDetails for {listingId}")
	return fs.getProductDetails(listingId = listingId)

def getFacebookProfileDetails(profileId : str):
	print(f"Calling getFacebookProfileDetails for {profileId}")
	return fs.getFacebookProfile(profileId = profileId)

def getTools():
	tools = []
	tools.append(searchMarketplaceForProducts)
	tools.append(getMarketplaceProductDetails)
	tools.append(getFacebookProfileDetails)
	return tools 
