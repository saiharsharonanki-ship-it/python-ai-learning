import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

print("STATUS:", response.status_code)
if response.status_code == 200:
    data = response.json()
    post_id = int(input("Enter post ID (1-100): "))
    if 1 <= post_id <= len(data):
        
        post = data[post_id - 1]
       
        print(f"Title: {post['title']}")
        print(f"Body: {post['body']}")
    else:
        print("Invalid post ID. Please enter a number between 1 and 100.")

    


   


else:
    print("API request failed!")