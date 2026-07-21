const http = require('http');

const server = http.createServer((req, res) => {
  // 打印请求信息，方便排查
  console.log(`[${new Date().toISOString()}] ${req.method} ${req.url}`);
  console.log('Headers:', JSON.stringify(req.headers, null, 2));

  res.writeHead(200, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify({
    code: 0,
    msg: "success",
    data: {
      total: 3,
      items: [
        {
          id: "001",
          title: "测试数据1",
          content: "这是第一条测试数据的内容，支持 **Markdown** 格式",
          url: "https://example.com/1",
          created_at: "2025-01-01 10:00:00",
          updated_at: "2025-01-02 15:30:00"
        },
        {
          id: "002",
          title: "测试数据2",
          content: "这是第二条测试数据的内容",
          url: "https://example.com/2",
          created_at: "2025-01-03 09:00:00",
          updated_at: "2025-01-03 09:00:00"
        },
        {
          id: "003",
          title: "测试数据3",
          content: "## 标题\n\n这是第三条测试数据，包含 Markdown 格式的列表：\n\n- 项目1\n- 项目2\n- 项目3",
          url: "https://example.com/3",
          created_at: "2025-01-05 14:00:00",
          updated_at: "2025-01-06 10:00:00"
        }
      ]
    }
  }));
});

const PORT = 3000;
server.listen(PORT, '0.0.0.0', () => {
  console.log(`Knot 自定义数据源测试服务运行在 http://0.0.0.0:${PORT}`);
  console.log(`本机 IP 地址:`);
  const os = require('os');
  const interfaces = os.networkInterfaces();
  for (const name of Object.keys(interfaces)) {
    for (const iface of interfaces[name]) {
      if (iface.family === 'IPv4' && !iface.internal) {
        console.log(`  http://${iface.address}:${PORT}`);
      }
    }
  }
});
