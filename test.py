#coding:utf-8
from baseproxy.proxy import AsyncMitmProxy
from baseproxy.proxy import CAAuth
from baseproxy.proxy import RspIntercept


class ImageInterceptor( RspIntercept):

    def deal_response(self, response):
        if response.get_header("Content-Type") and 'image' in response.get_header("Content-Type"):
            with open("./img/qiye2.jpg",'rb') as f:
                response.set_body_data(f.read())
        return response

# ca = CAAuth(ca_file = "ca.pem", cert_file = 'ca.crt')
# cnp = ca["www.baidu.com"]
# print(cnp)

if __name__ == "__main__":
    baseproxy = AsyncMitmProxy(https=True)
    baseproxy.register(ImageInterceptor)
    baseproxy.serve_forever()