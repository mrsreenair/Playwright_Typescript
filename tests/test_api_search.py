import requests
SEARCH = "http://localhost:3000/rest/products/search"
def search(word):
    answer = requests.get(SEARCH, params={"q": word})
    assert answer.status_code == 200
    return answer.json()["data"]
def test_search_apple():
    names = [item["name"] for item in search("apple")]
    assert "Apple Juice (1000ml)" in names
