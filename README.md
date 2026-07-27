# Ceworld TokenSaver Benchmark

评估和比较 AI Agent 框架在典型任务中的 Token 消耗效率。通过 Web 界面输入多个 Agent 在四项测评指标下的 Token 消耗量，系统自动计算综合评分并给出等级评定。

## 功能特性

- **多 Agent 对比**：动态添加/删除待测评的 Agent
- **四项测评指标**：打招呼 & 自我介绍 (T1)、数学推理 (T2)、完整项目构建 (T3)、了解项目结构 (T4)
- **自动评分**：基于 Token 消耗的相对评价，消耗越少得分越高
- **等级评定**：A (Token节省者🎉) / B / C / D (Token终结者☠️)
- **实时计算**：输入 Token 后自动刷新结果
- **简洁 UI**：左上角 Logo，中部表格化输入与展示

## 技术栈

| 层 | 技术 |
|----|------|
| 后端 | Python 3 + Flask |
| 前端 | 原生 HTML / CSS / JavaScript |
| 依赖 | Flask (Jinja2, Werkzeug) |

## 项目结构

```
.
├── app.py              # Flask 后端，路由与评分逻辑
├── templates/
│   └── index.html      # 前端页面
├── static/
│   └── logo.png        # 网站 Logo
├── SCORING.md          # 详细评分标准文档
└── README.md           # 本文件
```

## 快速部署

### 前置要求

- Python 3.8+
- pip 或 pip3

### 安装与启动

```bash
# 1. 克隆项目
git clone <repo-url>
cd agent-token-bench

# 2. 创建虚拟环境（推荐）
python3 -m venv venv
source venv/bin/activate   # Linux / macOS
# venv\Scripts\activate    # Windows

# 3. 安装依赖
pip install flask

# 4. 启动服务
python3 app.py
```

服务默认启动在 `http://0.0.0.0:8080`。

### 使用 systemd 部署（Linux）

```ini
[Unit]
Description=Agent Token Benchmark
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/agent-token-bench
ExecStart=/path/to/agent-token-bench/venv/bin/python3 app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

### 使用 Docker 部署

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install flask
EXPOSE 8080
CMD ["python3", "app.py"]
```

```bash
docker build -t agent-token-bench .
docker run -d -p 8080:8080 agent-token-bench
```

## API 文档

### `POST /calculate`

计算所有 Agent 的评分与等级。

**请求体：**

```json
{
  "agents": [
    { "name": "Agent A", "T1": 100, "T2": 200, "T3": 500, "T4": 300 },
    { "name": "Agent B", "T1": 150, "T2": 180, "T3": 400, "T4": 350 }
  ]
}
```

**响应：**

```json
{
  "results": [
    {
      "name": "Agent A",
      "total": 920.0,
      "grade": "A",
      "grade_label": "Token节省者🎉",
      "scores": { "T1": 200.0, "T2": 180.0, "T3": 240.0, "T4": 300.0 }
    }
  ]
}
```

## 评分方法

详细评分标准见 [SCORING.md](./SCORING.md)，核心要点：

- 总分 **1000 分**，按权重分配到四项指标
- 每项指标中 **Token 消耗最少者得满分**，其余按比例折算
- 根据总分评定 **A / B / C / D** 四个等级

## 开源协议

MIT License
