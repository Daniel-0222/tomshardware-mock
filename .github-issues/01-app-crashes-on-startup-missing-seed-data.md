### 描述

应用启动时崩溃，提示找不到 `seed_data` 模块。无法正常运行网站。

### 复现步骤

1. 克隆仓库
2. 安装依赖：`pip install -r requirements.txt`
3. 运行应用：`python site_sim/app.py`

### 期望行为

应用应该正常启动，数据库自动填充初始数据，网站可以在浏览器中访问。

### 实际行为

应用启动时抛出 `ModuleNotFoundError: No module named 'site_sim.seed_data'`，因为 `app.py` 中引用了 `from site_sim.seed_data import seed`，但仓库中不存在 `seed_data.py` 文件。

### 补充信息

- 每次启动都会复现
- 这是一个阻断性问题，导致整个应用完全无法运行
