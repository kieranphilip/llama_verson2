import requests

def get_cromwell_cloud_cover_open_meteo() -> int:
    """
    Fetches the current cloud cover percentage for Cromwell, NZ 
    from the open-source Open-Meteo API.
    
    :return: An integer between 0 and 100 representing cloud cover percentage,
             or None if the request fails.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    
    # Open-Meteo uses direct geographical coordinates for Cromwell, NZ
    query_params = {
        "latitude": -45.0466,
        "longitude": 169.1860,
        "current": "cloud_cover",
        "timezone": "auto"  # Detects and maps the response timeline to NZ standard time
    }
    
    try:
        # Make the GET request with a 10-second timeout
        response = requests.get(url, params=query_params, timeout=10)
        
        # Catch and flag any HTTP error codes cleanly
        response.raise_for_status() 
        
        data = response.json()
        
        # Open-Meteo groups active real-time data inside the ['current'] dictionary object
        return data['current']['cloud_cover']
        
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.RequestException as req_err:
        print(f"Network error occurred: {req_err}")
    except KeyError:
        print("Error: The API response format changed or 'cloud_cover' was absent.")
        
    return None

# --- Example Usage ---
if __name__ == "__main__":
    # No API Key string required!
    percentage = get_cromwell_cloud_cover_open_meteo()
    
    if percentage is not None:
        print(f"Current cloud cover in Cromwell, NZ (Open-Meteo): {percentage}%")
