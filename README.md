
---

# odm-product-agent

基于 **FastAPI** 的后端服务模板（支持 `.env` 配置、Swagger 文档、热重载开发）。

## ✨ 特性

- **FastAPI**：自动生成 API 文档（Swagger UI / ReDoc）
- **OpenAPI**：`/openapi.json` 可用于前后端联调与代码生成
- **配置文件**：使用 `.env` 管理 `HOST/PORT/API_PREFIX` 等
- **开发友好**：支持 `uvicorn --reload` 热重载

---

## 📦 环境要求

- Python 3.10+（建议 3.11）
- Windows / macOS / Linux 均可

---

## 🚀 快速开始

### 1) 创建虚拟环境并安装依赖

```bash
python -m venv .venv
```

Windows（PowerShell）：

```powershell
.\.venv\Scripts\Activate.ps1
```

安装依赖：

```bash
pip install fastapi uvicorn pydantic-settings
```

> 如果你有 `requirements.txt`，也可以：`pip install -r requirements.txt`

---

### 2) 创建 `.env`（项目根目录）

在项目根目录新建 `.env`：

```env
APP_NAME=odm-product-agent
APP_VERSION=0.1.0

HOST=127.0.0.1
PORT=5000

API_PREFIX=/api/v1
LOG_LEVEL=info
```

---

### 3) 配置读取（`core/config.py`）

```python
from pydantic_settings import BaseSettings, SettingsConfigDict

class AppConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8-sig",  # Windows 常见：避免 UTF-8 BOM 导致读取失败
    )

    app_name: str = "odm-product-agent"
    app_version: str = "0.1.0"

    host: str = "127.0.0.1"
    port: int = 5000

    api_prefix: str = "/api/v1"
    log_level: str = "info"

appConfig = AppConfig()
```

---

### 4) 应用入口（`main.py`）

```python
from fastapi import FastAPI
from core.config import appConfig
from modules.health.controller import router as health_router

app = FastAPI(title=appConfig.app_name, version=appConfig.app_version)
app.include_router(health_router, prefix=appConfig.api_prefix)
```

---

## ▶️ 启动方式

### 方式 A（推荐）：命令行启动（热重载最稳）

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 5000 --log-level info
```

### 方式 B：用 `run.py` 读取 `.env` 启动

新建 `run.py`：

```python
import uvicorn
from core.config import appConfig

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=appConfig.host,
        port=appConfig.port,
        reload=True,
        log_level=appConfig.log_level,
    )
```

启动：

```bash
python run.py
```

---

## 📚 API 文档与链接

假设 `.env` 使用的是：

- `HOST=127.0.0.1`
- `PORT=5000`
- `API_PREFIX=/api/v1`

那么链接如下：

- Swagger UI（API 文档）：`http://127.0.0.1:5000/docs`
- ReDoc：`http://127.0.0.1:5000/redoc`
- OpenAPI JSON：`http://127.0.0.1:5000/openapi.json`

如果你的路由是：

```python
@router.get("/hello/{name}", summary="打招呼2")
```

最终路径会变成：

- `GET http://127.0.0.1:5000/api/v1/hello/张三`

---

## 🧰 常见问题（Troubleshooting）

### 1) 改了接口 summary，但 `/openapi.json` 没变

优先检查是不是**端口上还有旧进程**在监听（Windows）：

```powershell
netstat -ano | findstr :5000
```

如果看到 `LISTENING <PID>`，强制结束：

```powershell
taskkill /PID <PID> /T /F
```

然后再重新启动服务，刷新：

- `http://127.0.0.1:5000/openapi.json`

> 说明：IDE 关闭窗口不一定会自动回收 `uvicorn --reload` 的子进程，导致旧服务仍占用端口。

---

### 2) 启动时报 `ValidationError ... Extra inputs are not permitted`，字段名前有奇怪字符

典型错误长这样（注意 `app_name` 前面多一个不可见字符）：

- `﻿app_name Extra inputs are not permitted`

原因：你的 `.env` 文件是 **UTF-8 with BOM** 编码。

解决方案（二选一）：

- **推荐**：在 `SettingsConfigDict` 里使用 `env_file_encoding="utf-8-sig"`（已在示例中加入）
- 或把 `.env` 改存为 **UTF-8（无 BOM）**

---

### 3) 不要把 `app` 写成 `async def app(scope, receive, send)`

在 FastAPI 项目中，`app` 通常应为：

```python
app = FastAPI()
```

如果你又定义了：

```python
async def app(scope, receive, send): ...
```

会覆盖 FastAPI 实例，导致文档/路由行为异常。

---

## 📁 推荐项目结构

```text
odm-product-agent/
├─ core/
│  └─ config.py
├─ modules/
│  └─ health/
│     └─ controller.py
├─ main.py
├─ run.py
├─ .env
└─ README.md
```

---

## 📜 License

建议：MIT License（如需可添加 `LICENSE` 文件）。

---