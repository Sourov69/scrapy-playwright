from scrapy import Spider, Request

from playwright.async_api import Page

def start_request(self):
    yield Request(
        ulr = "https://httpbin.org/get",
        meta={"playwright": True, "playwright_include_page":True}
    )

def parse(self, response, **kwargs):
    page : Page = response.meta["playwright_include_page"]
    yield Request(
        url="https://httpbin.org/headers",
        callback=self.parse_headers,
        meta={
            "playwright": True,
            "playwright_page": page
        }
    )