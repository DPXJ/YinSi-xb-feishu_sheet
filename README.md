# 飞书技能工具集

> 飞书文档和表格的创建、增删改查完整技能集

---

## 📚 文档说明

### **技能文档**
- **`feishu_sheet_skill.md`** - 飞书表格操作技能完整总结（核心文档）
  - 包含所有API端点说明
  - 完整的使用示例
  - 注意事项和最佳实践

### **操作指南**
- **`飞书表格更新指南.md`** - 飞书表格更新的详细操作指南
  - 配置参数说明
  - 常见问题解决

---

## 🛠️ 实用脚本

### **1. 表格管理脚本**

#### **`feishu_table_manager.py`** - 多维表格完整管理
**功能：**
- ✅ 创建飞书多维表格
- ✅ 自定义字段创建（删除默认多余字段）
- ✅ 批量导入数据
- ✅ 转移表格所有权

**使用方法：**
```bash
python3 feishu_table_manager.py
```

**适用场景：**
- 创建新的多维表格应用
- 批量导入账号密码等数据
- 表格结构优化

---

#### **`create_team_table.py`** - 团队表格创建
**功能：**
- ✅ 创建团队成员表格
- ✅ 生成团队数据
- ✅ 批量导入成员信息

**适用场景：**
- 团队成员管理
- 组织架构建立

---

### **2. 数据操作脚本**

#### **`update_feishu_sheet_correct.py`** - Sheet表格更新（推荐）
**功能：**
- ✅ 读取表格数据
- ✅ 写入/更新数据
- ✅ 清除表格内容
- ✅ 自动字段映射

**核心函数：**
```python
# 读取数据
data = read_sheet_data(token, spreadsheet_token, sheet_id)

# 写入数据
write_data_to_sheet(token, spreadsheet_token, sheet_id, start_row, data_rows)

# 清除数据
clear_sheet_data(token, spreadsheet_token, sheet_id)
```

**适用场景：**
- 定期数据更新
- 批量数据导入
- 表格数据同步

---

#### **`update_feishu_sheet_final.py`** - 最终优化版
**功能：**
- ✅ 增强的错误处理
- ✅ 更稳定的数据写入
- ✅ 完整的日志输出

**适用场景：**
- 生产环境使用
- 大批量数据处理

---

#### **`导入飞书表格.py`** - 通用导入工具
**功能：**
- ✅ 支持多种数据源
- ✅ 灵活的字段映射
- ✅ 批量导入

**适用场景：**
- 从其他系统迁移数据
- Excel/CSV导入到飞书

---

### **3. 数据生成脚本**

#### **`generate_resumes.py`** - 简历生成工具
**功能：**
- ✅ 批量生成简历
- ✅ 导入到飞书表格
- ✅ 自动填充字段

**适用场景：**
- VC专职人员报备
- 候选人信息管理

---

### **4. 数据同步脚本**

#### **`x_ai_hotspot_to_feishu.py`** - AI热点同步
**功能：**
- ✅ 获取AI热点数据
- ✅ 自动同步到飞书表格
- ✅ 定时任务支持

**适用场景：**
- 资讯汇总
- 内容运营

---

## ⚙️ 配置文件

### **`wiki_sheet_info.json`** - Wiki表格信息配置
```json
{
  "wiki_token": "xxx",
  "spreadsheet_token": "xxx",
  "sheet_id": "xxx"
}
```

**获取方法：**
1. `wiki_token` - 从Wiki链接中获取
2. `spreadsheet_token` - 通过API获取或从浏览器开发者工具获取
3. `sheet_id` - 从浏览器URL的`?sheet=`参数获取

---

## 🔑 核心API端点

| 功能 | 端点 |
|------|------|
| 认证 | `POST /open-apis/auth/v3/tenant_access_token/internal` |
| 读取Sheet | `GET /open-apis/sheets/v2/spreadsheets/{token}/values/{sheet_id}!A1:Z1000` |
| 写入Sheet | `PUT /open-apis/sheets/v2/spreadsheets/{token}/values` |
| 创建Bitable | `POST /open-apis/bitable/v1/apps` |
| 创建字段 | `POST /open-apis/bitable/v1/apps/{token}/tables/{id}/fields` |
| 导入记录 | `POST /open-apis/bitable/v1/apps/{token}/tables/{id}/records/batch_create` |

---

## 📋 快速开始

### **1. 环境准备**
```bash
# 安装依赖
pip install requests
```

### **2. 配置应用凭证**
在每个脚本中修改以下配置：
```python
APP_ID = "your_app_id"
APP_SECRET = "your_app_secret"
```

### **3. 运行脚本**
```bash
# 创建表格
python3 feishu_table_manager.py

# 更新数据
python3 update_feishu_sheet_correct.py

# 生成简历
python3 generate_resumes.py
```

---

## 💡 使用场景示例

### **场景1：创建新的多维表格**
```bash
python3 feishu_table_manager.py
```
自动完成：创建表格 → 创建字段 → 导入数据 → 转移所有权

### **场景2：批量导入数据**
```python
# 准备数据
members = [
    {"name": "张三", "role": "销售", "phone": "13800138000"},
    {"name": "李四", "role": "技术", "phone": "13900139000"}
]

# 使用 update_feishu_sheet_correct.py 导入
python3 update_feishu_sheet_correct.py
```

### **场景3：定期更新表格数据**
```python
# 读取现有数据
existing = read_sheet_data(token, spreadsheet_token, sheet_id)

# 追加新数据
new_row = len(existing) + 1
write_data_to_sheet(token, spreadsheet_token, sheet_id, new_row, [["新数据"]])
```

---

## ⚠️ 注意事项

1. **权限配置** - 确保飞书应用有相应的权限
2. **Token有效期** - Tenant token有效期为2小时
3. **API限制** - 单次写入建议不超过1000行
4. **Sheet ID获取** - 从浏览器URL的`?sheet=`参数获取
5. **数据格式** - 所有数据必须是二维数组格式

---

## 📖 学习资源

- **飞书开放平台**: https://open.feishu.cn/
- **Sheets API文档**: https://open.feishu.cn/document/server-docs/docs/sheets-v3/
- **Bitable API文档**: https://open.feishu.cn/document/server-docs/docs/bitable-v1/

---

## 📦 文件清单

```
飞书skill/
├── README.md                           # 本文件
├── feishu_sheet_skill.md              # 技能总结（核心）
├── 飞书表格更新指南.md                  # 操作指南
├── wiki_sheet_info.json               # 配置文件
│
├── feishu_table_manager.py            # 表格管理脚本
├── create_team_table.py               # 团队表格创建
├── update_feishu_sheet_correct.py     # 数据更新（推荐）
├── update_feishu_sheet_final.py       # 数据更新（优化版）
├── 导入飞书表格.py                     # 通用导入工具
├── generate_resumes.py                # 简历生成工具
└── x_ai_hotspot_to_feishu.py          # AI热点同步
```

---

**创建时间**: 2026-02-07
**版本**: v1.0
**维护者**: Claude Code
