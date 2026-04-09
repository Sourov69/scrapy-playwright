# Proxy Support

from scrapy import Spider, Request

class ProxySpider(Spider):
    name = "proxy"
    custom_settings = {
        "PLAYWRIGHT_LAUNCH_OPTION" : {
            "proxy" : {
                "server": "http://myproxy.com:3128",
                "username": "user",
                "password": "pass",
            },
        }
    }
    def start_requests(self):
        yield Request("http://htpbin.org.get", meta={"playwright": True})

    def parse(self, response, **kwargs):
        print(response.text)

# proxies can also be set at the context level with the playwright_contexts setting

PLAYWRIGHT_CONTEXT = {
    "default": {
        "proxy": {
            "server": "http://default-proxy.com:3128",
            "username": "user1",
            "password": "pass1"
        },
    "alternative": {
        "proxy": {
            "server": "http://default-proxy.com:3128",
            "username": "user2",
            "password": "pass2"
        }
    }
    }
}