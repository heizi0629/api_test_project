"""
天气API测试用例
"""
import pytest
import allure
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_test_project.config import WEATHER_API_KEY, WEATHER_BASE_URL
from api_test_project.base_api import BaseAPI


@allure.feature("天气查询")
class TestWeather:

    @pytest.fixture(autouse=True)
    def setup(self):
        self.api = BaseAPI()
        yield
        self.api.close()

    @allure.story("查询城市天气")
    @pytest.mark.parametrize("city", ["上海", "北京", "广州", "深圳"])
    def test_weather_query(self, city):
        with allure.step("发送请求"):
            url = f"{WEATHER_BASE_URL}/query"
            params = {
                "city": city,
                "key": WEATHER_API_KEY
            }
            response = self.api.get(url, params=params)
            result = response.json()

        with allure.step("验证结果"):
            assert result["error_code"] == 0, f"{city} failed: {result.get('reason')}"
            assert "result" in result

        with allure.step("提取天气信息"):
            realtime = result["result"]["realtime"]
            temperature = realtime["temperature"]
            info = realtime["info"]
            humidity = realtime["humidity"]

            allure.attach(f"{city}", "city")
            allure.attach(f"{info}", "weather")
            allure.attach(f"{temperature}C", "temp")
            allure.attach(f"{humidity}%", "humidity")

            print(f"{city}: {info}, {temperature}C, humidity={humidity}%")

    @allure.story("查询不存在城市")
    def test_weather_invalid_city(self):
        with allure.step("发送请求"):
            url = f"{WEATHER_BASE_URL}/query"
            params = {
                "city": "火星",
                "key": WEATHER_API_KEY
            }
            response = self.api.get(url, params=params)
            result = response.json()

        with allure.step("验证结果"):
            assert result["error_code"] != 0


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--alluredir=allure-results"])
