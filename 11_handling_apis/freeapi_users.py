import requests

def fetch_random_users_freeapi():
    # https://prod-main-api-704464-00tre1p1erm.compute.instacloud-edge.com/api/v1/public/randomusers
    url = "https://prod-main-api-704464-00tre1p1erm.compute.instacloud-edge.com/api/v1/public/randomusers"
    response = requests.get(url) # data will come as string
    data = response.json() # convert data to json

    # check 
    if data["success"] and "data" in data:
        user_data = data["data"]
        # print("user_data: ",user_data)
        for user in user_data["data"]:
            user_name = user["name"]["first"]
            country = user["location"]["country"]
            return user_name,country
    else:
        raise Exception("Failed to fetch user")


def main():
    try:
        user_name, country = fetch_random_users_freeapi()
        print(f"Username: {user_name} \n Country: {country}")
    except TypeError as e:
        print(e)
        


if __name__ == "__main__":
    main()
