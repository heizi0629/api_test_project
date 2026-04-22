import requests


class BaseAPI:
    """API基类"""

    def __init__(self):
        self.session = requests.Session()

    def get(self, url, **kwargs):
        """GET请求"""
        return self.session.get(url, **kwargs)

    def post(self, url, **kwargs):
        """POST请求"""
        return self.session.post(url, **kwargs)

    def close(self):
        """关闭会话"""
        self.session.close()
