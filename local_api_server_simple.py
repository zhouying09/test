#!/usr/bin/env python3
"""
本地可运行的接口服务（无需第三方依赖）
使用 Python 内置的 http.server 实现
请求方式：GET / POST
请求头约定：
  - Content-Type: application/json
  - X-Username: 用户名
返回：符合约定格式的 JSON 数据
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from datetime import datetime
from urllib.parse import urlparse, parse_qs


class APIHandler(BaseHTTPRequestHandler):
    """自定义请求处理器"""

    def _set_headers(self, status_code=200, content_type='application/json'):
        """设置响应头"""
        self.send_response(status_code)
        self.send_header('Content-Type', content_type)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, X-Username')
        self.end_headers()

    def _get_headers(self):
        """获取请求头"""
        headers = {}
        for key, value in self.headers.items():
            headers[key] = value
        return headers

    def _send_json_response(self, status_code, data):
        """发送 JSON 响应"""
        self._set_headers(status_code)
        response = json.dumps(data, ensure_ascii=False).encode('utf-8')
        self.wfile.write(response)

    def _validate_headers(self):
        """验证请求头"""
        content_type = self.headers.get('Content-Type', '')
        username = self.headers.get('X-Username')

        if 'application/json' not in content_type:
            return False, {
                "code": 400,
                "msg": "Invalid Content-Type, expected application/json",
                "data": None
            }, None

        return True, None, username

    def do_OPTIONS(self):
        """处理 OPTIONS 请求（CORS 预检）"""
        self._set_headers()

    def do_GET(self):
        """处理 GET 请求"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path

        # 路由分发
        if path == '/api/hello':
            self.handle_hello()
        elif path == '/api/user/info':
            self.handle_user_info()
        elif path == '/api/status':
            self.handle_status()
        else:
            self._send_json_response(404, {
                "code": 404,
                "msg": "Endpoint not found",
                "data": None
            })

    def do_POST(self):
        """处理 POST 请求"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path

        # 路由分发
        if path == '/api/hello':
            self.handle_hello()
        elif path == '/api/user/info':
            self.handle_user_info()
        elif path == '/api/status':
            self.handle_status()
        else:
            self._send_json_response(404, {
                "code": 404,
                "msg": "Endpoint not found",
                "data": None
            })

    def handle_hello(self):
        """处理 /api/hello 接口"""
        valid, error_response, username = self._validate_headers()

        if not valid:
            self._send_json_response(400, error_response)
            return

        username = username or 'Guest'

        # 尝试读取请求体（可选）
        content_length = int(self.headers.get('Content-Length', 0))
        request_body = {}
        if content_length > 0:
            try:
                request_body = json.loads(self.rfile.read(content_length).decode('utf-8'))
            except:
                pass

        response_data = {
            "code": 200,
            "msg": "success",
            "data": {
                "items": [
                    {
                        "id": "hello-001",
                        "title": f"Hello, {username}!",
                        "content": f"欢迎使用Knot自定义数据源服务，当前用户：{username}，时间戳：{datetime.now().isoformat()}"
                    }
                ]
            }
        }
        self._send_json_response(200, response_data)

    def handle_user_info(self):
        """处理 /api/user/info 接口"""
        valid, error_response, username = self._validate_headers()

        if not valid:
            self._send_json_response(400, error_response)
            return

        if not username:
            self._send_json_response(401, {
                "code": 401,
                "msg": "X-Username header is required",
                "data": None
            })
            return

        # 读取请求体（POST 请求可以包含查询参数）
        content_length = int(self.headers.get('Content-Length', 0))
        request_body = {}
        if content_length > 0:
            try:
                request_body = json.loads(self.rfile.read(content_length).decode('utf-8'))
            except:
                pass

        # 模拟用户数据库
        user_database = {
            "v_zygzhou": {
                "id": "10001",
                "title": "v_zygzhou",
                "content": "用户角色：admin，邮箱：v_zygzhou@example.com，项目数：4897，最后登录：2026-07-15T03:31:41Z"
            },
            "alice": {
                "id": "10002",
                "title": "alice",
                "content": "用户角色：developer，邮箱：alice@example.com，项目数：15，最后登录：2026-07-14T10:00:00Z"
            },
            "bob": {
                "id": "10003",
                "title": "bob",
                "content": "用户角色：viewer，邮箱：bob@example.com，项目数：3，最后登录：2026-07-13T08:30:00Z"
            }
        }

        user_info = user_database.get(username)

        if not user_info:
            self._send_json_response(404, {
                "code": 404,
                "msg": f"User '{username}' not found",
                "data": None
            })
            return

        # 返回符合 GetCustomDataRsp 规范的数据
        response_data = {
            "code": 200,
            "msg": "success",
            "data": {
                "items": [user_info]
            }
        }

        self._send_json_response(200, response_data)

    def handle_status(self):
        """处理 /api/status 接口"""
        # 读取请求体（可选）
        content_length = int(self.headers.get('Content-Length', 0))
        request_body = {}
        if content_length > 0:
            try:
                request_body = json.loads(self.rfile.read(content_length).decode('utf-8'))
            except:
                pass

        response_data = {
            "code": 200,
            "msg": "success",
            "data": {
                "items": [
                    {
                        "id": "status-001",
                        "title": "服务状态",
                        "content": f"服务运行中 | 版本：1.0.0 | 时间戳：{datetime.now().isoformat()}"
                    }
                ]
            }
        }

        self._send_json_response(200, response_data)

    def log_message(self, format, *args):
        """自定义日志输出"""
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {format % args}")


def run_server(host='0.0.0.0', port=5000):
    """启动服务器"""
    server = HTTPServer((host, port), APIHandler)

    print("=" * 60)
    print("本地接口服务启动成功！")
    print("=" * 60)
    print(f"\n服务地址: http://{host}:{port}")
    print("\n可用接口：")
    print("  GET /api/hello       - 欢迎接口")
    print("  GET /api/user/info   - 获取用户信息（需要 X-Username 请求头）")
    print("  GET /api/status       - 服务状态")
    print("\n请求头要求：")
    print("  Content-Type: application/json")
    print("  X-Username: <用户名>")
    print("\n测试示例：")
    print(f'  curl -H "Content-Type: application/json" -H "X-Username: v_zygzhou" http://localhost:{port}/api/hello')
    print("\n按 Ctrl+C 停止服务")
    print("=" * 60)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n\n服务已停止")
        server.shutdown()


if __name__ == '__main__':
    run_server()