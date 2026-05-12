### 描述

首页的 CPUs、GPUs、Laptops 板块始终显示"No articles available in this section"，即使数据库中有对应分类的文章。

### 复现步骤

1. 启动应用并确保数据库中有文章数据
2. 访问首页
3. 滚动到 CPUs、GPUs、Laptops 板块

### 期望行为

这些板块应该显示对应分类下的最新文章卡片，与 Reviews、Best Picks 等板块一样正常展示内容。

### 实际行为

CPUs、GPUs、Laptops 板块显示"No articles available in this section"。这是因为模板中使用的变量名（`cpus_articles`、`gpus_articles`、`laptops_articles`）与后端传入的变量名（`cpus`、`gpus`、`laptops`）不一致。

### 补充信息

- Reviews、Best Picks、Features、Deals 板块不受影响，因为变量名一致
- 每次访问首页都能复现
