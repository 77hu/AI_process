<p align="right"><a href="README.md">English</a> | <b>中文</b></p>

# AI_process
亚马迹多语言Listing生成器，基于PyQt5 + LangChain实现亚马逊商品Listing的AI自动生成。  
本项目针对跨境电商场景，使用PyQt5构建桌面GUI，集成火山引擎Ark API（豆包模型），支持法语、德语、英语、西班牙语、意大利语、荷兰语六大语言的商品Listing一键生成。  
项目封装了**AI接口设置、产品信息录入、关键词管理、敏感词过滤、结果展示与复制**等通用模块，极大减少了跨境电商卖家编写Listing的时间和精力。

# 时间表
#### 2025.05.09
初版项目搭建，确定PyQt5 + LangChain技术路线  
#### 2025.05.12
完成主界面GUI开发（513行），实现7大功能区块布局  
#### 2025.05.15
完成config.json API凭证配置，接入Volcengine Ark API  
#### 2025.05.17
搭建LangChain Agent框架（DoubaoChatAgent），完成模型接入骨架  
#### 2025.05.21
优化UI样式系统，统一Microsoft YaHei字体 + #4A90D9蓝色主题

# 目录
<a href="#1-项目介绍">1 项目介绍</a>  
- <a href="#关于多语言listing生成">1.1 关于多语言Listing生成</a>  
- <a href="#目录结构">1.2 目录结构</a>  
- <a href="#依赖">1.3 依赖</a>  
- <a href="#架构设计">1.4 架构设计</a>  

<a href="#如何使用">2 如何使用</a>  
- <a href="#配置api">2.1 配置API</a>  
- <a href="#启动应用">2.2 启动应用</a>  
- <a href="#界面使用说明">2.3 界面使用说明</a>  
- <a href="#ai代理层开发">2.4 AI代理层开发</a>  

<a href="#开发说明">3 开发说明</a>  

<a href="#已知问题">4 已知问题</a>  


# 1 项目介绍
## 1.1 关于多语言Listing生成
亚马逊跨境电商卖家需要在多个欧洲站点上架商品，每个站点需要不同语言的Listing（标题、五点描述、搜索关键词、长描述）。传统方式需要人工翻译或外包，成本高、效率低、质量不一。

目前常见的解决方案对比：

| 方法名称 | 相关要点 |
| ------ | ------ |
| 人工翻译 | 质量高但成本极高，每个SKU需要多语言翻译费用 |
| 机器翻译（Google Translate） | 速度快但不够专业，不符合电商Listing优化规范 |
| 付费SaaS工具 | 按月订阅成本高，功能固定不够灵活 |
| AI大模型生成 | 本项目采用的方案，兼顾质量、速度和成本，可定制化Prompt |

本项目使用**PyQt5桌面应用 + 大语言模型**方案，用户只需填写产品基础信息，系统即可自动生成6大语言的高质量Listing内容，支持：
- 搜索关键词（Search Terms）优化
- 多语言标题生成
- 五点描述（Bullet Points）
- 长描述（Long Description）
- 敏感词自动过滤
- 字数统计与一键复制

## 1.2 目录结构
### 1.2.1 基本配置
| 序号 | 文件名称 | 说明 |
| ------ | ------ | ------ |
| 1 | `main.py` | 应用入口（17行） |
| 2 | `config.json` | API凭证配置（API Key / Endpoint / Model） |
| 3 | `ui/` | UI模块目录 |
| 4 | `系统架构.png` | 系统架构设计图 |

### 1.2.2 UI模块
| 序号 | 文件名称 | 说明 |
| ------ | ------ | ------ |
| 1 | `ui/__init__.py` | 包初始化 |
| 2 | `ui/main_window.py` | 主界面GUI（513行，7大功能区块） |
| 3 | `ui/AI_model.py` | AI代理层（LangChain框架，14行骨架） |

## 1.3 依赖
```
pip install PyQt5 langchain langchain-openai
```

## 1.4 架构设计

```
main.py (入口)
   │
   ├── ui/main_window.py    — 513行 完整 GUI
   │     ├── AI接口设置区（API Key/Endpoint/Model）
   │     ├── 控制栏（分类码/加载/保存/新建/语言选择）
   │     ├── 产品信息区（标题/描述/颜色/尺寸/类目/图片）
   │     ├── 关键词数据区（流量词/ASIN词等四栏）
   │     ├── 敏感词过滤区
   │     ├── 操作按钮（生成搜索词/一键生成）
   │     └── 结果展示区（搜索词/标题/BP/描述+字数统计）
   │
   ├── ui/AI_model.py       — LangChain Agent 框架搭建
   └── config.json          — Volcengine Ark API 凭证管理
```

# 2 如何使用
## 2.1 配置API
在`config.json`中配置火山引擎Ark API：
```json
{
    "api_key": "your-api-key-here",
    "endpoint_url": "doubao-seed-2-0-pro-260215",
    "model": "URL：https://ark.cn-beijing.volces.com/api/v3"
}
```
- `api_key`：火山引擎API密钥
- `endpoint_url`：模型名称
- `model`：API端点URL（需带"URL："前缀）

## 2.2 启动应用
```
python main.py
```
启动后显示Fusion风格的PyQt5窗口，包含7个功能区块。

## 2.3 界面使用说明
界面分为7个区块，从上到下依次为：

| 区块 | 功能 | 关键组件 |
|------|------|---------|
| AI接口设置 | 配置大模型API | API Key、Endpoint URL、Model名称 |
| 控制栏 | 操作控制 | 分类代码、加载/保存/新建按钮、语言下拉框 |
| 产品信息 | 输入产品基础信息 | 标题/描述/颜色/尺寸/类目/图片选择 |
| 关键词数据 | 输入关键词研究数据 | 四列布局：流量词/标题/重复词/ASIN词 |
| 敏感词过滤 | 品牌/促销词排除 | 可编辑多行文本区 |
| 操作按钮 | 触发AI生成 | 生成搜索词 / 一键生成标题和五点 |
| 生成结果 | 展示AI输出 | 搜索词/标题/五点/描述（只读+复制按钮） |

## 2.4 AI代理层开发
`ui/AI_model.py` 使用LangChain框架搭建DoubaoChatAgent：
```python
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

class DoubaoChatAgent:
    def __init__(self):
        # 读取config.json
        # 解析Volcengine Ark API base_url
        # 创建ChatOpenAI实例
        pass
```
模型支持OpenAI兼容接口，通过`langchain_openai.ChatOpenAI`调用。

# 3 开发说明
- 自研样式组件系统（`section()` / `label()` / `text_area()` / `btn()` 等辅助函数），统一UI风格
- Fusion跨平台风格，确保Windows/macOS/Linux视觉一致性
- MVC分层架构，UI层与AI代理层解耦

# 4 已知问题
1. `ui/AI_model.py` 为骨架代码，`config_path` 变量需在使用前定义
2. GUI按钮事件尚未绑定到AI代理方法
3. `config.json`包含API Key，建议加入`.gitignore`
