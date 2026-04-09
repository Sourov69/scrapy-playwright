import scrapy

class AwesomeSpider(scrapy.Spider):
    name = "awesome"

    def start_requests(self):

        # GET request
        yield scrapy.Request("https://httpbin.org/get", meta={"playwright": True})

        # POST request
        yield scrapy.Request(
            url = "https://httpbin.org/post",
            formdata={"foo", "bar"},
            meta={"playwright": True}
        )

        def parse(self, response, **kwargs):
            return {"url": response.url}