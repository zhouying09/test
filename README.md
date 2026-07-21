# 本地接口服务

一个简单、本地可运行的 HTTP 接口服务，符合约定的请求头和返回格式。

## 功能特性

- ✅ POST 请求方式
- ✅ 请求头约定：`Content-Type: application/json` 和 `X-Username: 用户名`
- ✅ 返回标准 JSON 格式
- ✅ 基于 `X-Username` 的用户识别
- ✅ 错误处理和状态码

## 快速开始
或者使用knot-test-server.js

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动服务

```bash
python local_api_server_simple.py
```

服务将在 `http://localhost:5000` 启动

### 3. 测试接口

#### 使用 curl 测试

```bash
# 测试欢迎接口
curl -H "Content-Type: application/json" \
     -H "X-Username: v_zygzhou" \
     http://localhost:5000/api/hello

# 测试用户信息接口
curl -H "Content-Type: application/json" \
     -H "X-Username: v_zygzhou" \
     http://localhost:5000/api/user/info

# 测试状态接口
curl http://localhost:5000/api/status
```

#### 使用 Python 测试脚本

```bash
python test_api.py
```

## 接口说明

### 1. GET /api/hello

欢迎接口，返回简单的欢迎信息

**请求头:**
- `Content-Type: application/json` (必需)
- `X-Username: <用户名>` (必需)

**响应示例:**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "username": "v_zygzhou",
    "greeting": "Hello, v_zygzhou!",
    "timestamp": "2026-07-15T03:31:41.169Z",
    "request_info": {
      "method": "GET",
      "path": "/api/hello",
      "headers_received": {
        "Content-Type": "application/json",
        "X-Username": "v_zygzhou"
      }
    }
  }
}
```

### 2. GET /api/user/info

获取用户信息接口，根据 `X-Username` 返回对应的用户信息

**请求头:**
- `Content-Type: application/json` (必需)
- `X-Username: <用户名>` (必需)

**响应示例 (成功):**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "user_id": "10001",
    "username": "v_zygzhou",
    "email": "v_zygzhou@example.com",
    "role": "admin",
    "projects_count": 4897,
    "last_login": "2026-07-15T03:31:41Z"
  }
}
```

**响应示例 (用户不存在):**
```json
{
  "code": 404,
  "message": "User 'unknown' not found",
  "data": null
}
```

### 3. GET /api/status

服务状态接口，不需要认证即可访问

**响应示例:**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "status": "running",
    "service": "Local API Server",
    "version": "1.0.0",
    "timestamp": "2026-07-15T03:31:41.169Z"
  }
}
```

## 预置用户

服务内置了以下测试用户：

- `v_zygzhou` - 管理员角色，4897 个项目
- `alice` - 开发者角色
- `bob` - 查看者角色

## 错误码说明

- `200` - 成功
- `400` - 请求错误（如 Content-Type 不正确）
- `401` - 未授权（缺少 X-Username）
- `404` - 用户不存在或接口不存在

## 扩展说明

如需添加更多用户或接口，请编辑 `local_api_server.py`：

1. 在 `user_database` 字典中添加新用户
2. 使用 `@app.route()` 装饰器添加新接口
3. 遵循相同的返回格式：`{"code": ..., "message": ..., "data": ...}`

## 技术栈

- Python 3.x
- Flask 3.0.0
