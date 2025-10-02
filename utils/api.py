import json


from utils.http_methods import HttpMethods  # импорт класса Http_methods


base_url = "https://rahulshettyacademy.com"
key = "?key=qaclick123"

class Google_maps_api():
    """Класс содержащий методы, для тестирования Google maps api"""

    @staticmethod
    def create_new_place():
        """Метод по созданию новой локации"""

        json_for_create_new_place = {
            "location": {
            "lat": -38.383494,
            "lng": 33.427362
            }, "accuracy": 50,
            "name": "Frontline house",
            "phone_number": "(+91) 983 893 3937",
            "address": "29, side layout, cohen 09",
            "types": [
             "shoe park",
            "shop"
             ],
             "website": "http://google.com",
            "language": "French-IN"
        }

        post_resource = "/maps/api/place/add/json"  # ресурс метода POST
        post_url = base_url + post_resource + key
        print(post_url)
        result_post = HttpMethods.post(post_url, json_for_create_new_place)  # отправка метода POST, в котором мы указываем url и body
        print(json.dumps(result_post.json(), indent=4, sort_keys=True))
        print(result_post.status_code)
        return result_post

    @staticmethod
    def get_new_place(place_id):
        get_resourse = '/maps/api/place/get/json'
        get_url = base_url + get_resourse + key + "&place_id=" + place_id
        print(get_url)
        result_get = HttpMethods.get(get_url)
        print(result_get.status_code)
        print(json.dumps(result_get.json(),indent=4, sort_keys= True))
        return result_get


    @staticmethod
    def put_place(place_id):
        put_resourse = '/maps/api/place/update/json'
        put_url = base_url + put_resourse + key
        print(put_url)
        json_for_update = {}
        json_for_update['place_id'] = place_id
        json_for_update['address'] = '100 Lenina street, RU'
        json_for_update['key'] = 'qaclick123'
        result_put = HttpMethods.put(put_url, json_for_update)
        print(result_put.status_code)
        print(json.dumps(result_put.json(),indent=4, sort_keys= True))
        return result_put

    @staticmethod
    def delete_place(place_id):
        delete_resourse = '/maps/api/place/delete/json'
        delete_url =base_url + delete_resourse + key
        json_for_delete = {}
        json_for_delete ['place_id'] = place_id
        result_delete = HttpMethods.delete(delete_url, json_for_delete)
        print(f'status code {result_delete}')
        print(result_delete.json())


