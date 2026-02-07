# 飞书表格操作技能 (Feishu Sheet Skill)

> 快速增删改查飞书多维表格，支持wiki嵌入表格的完整操作方案

## 触发条件

当用户需要以下操作时触发此技能：
- 操作飞书表格（读取、写入、更新、删除）
- 批量导入数据到飞书表格
- 创建飞书多维表格
- 从飞书表格读取数据
- 自动化飞书表格操作
- VC人员报备、团队管理等需要飞书表格的场景
- 数据同步到飞书表格

触发词：飞书表格、feishu sheet、飞书数据、表格操作、批量导入飞书、飞书多维表格

## 核心功能

### 1. 数据操作
- ✅ 读取表格数据（支持指定范围）
- ✅ 写入单行数据
- ✅ 批量写入数据
- ✅ 清除数据（保留表头）
- ✅ 更新指定单元格
- ✅ 追加数据到末尾

### 2. 字段处理
- ✅ 自动识别表头
- ✅ 字段顺序映射
- ✅ 空字段自动填充
- ✅ 保留原有字段名
- ✅ 支持下拉选项字段

### 3. 表格管理
- ✅ 创建多维表格
- ✅ 自定义字段创建
- ✅ 批量导入数据
- ✅ 转移表格所有权
- ✅ 表格结构优化

### 4. 数据验证
- ✅ 写入结果验证
- ✅ 数据完整性检查
- ✅ 错误提示和处理

## 使用方法

### 快速开始

1. **配置飞书应用凭证**
```python
APP_ID = "your_app_id"
APP_SECRET = "your_app_secret"
```

2. **获取表格信息**
- SPREADSHEET_TOKEN: 从Wiki URL或API获取
- SHEET_ID: 从浏览器URL的`?sheet=`参数获取

3. **执行操作**
```python
# 读取数据
data = read_sheet_data(token, spreadsheet_token, sheet_id)

# 写入数据
write_data_to_sheet(token, spreadsheet_token, sheet_id, 2, rows)

# 清除数据
clear_sheet_data(token, spreadsheet_token, sheet_id)
```

## 核心函数

### get_tenant_token()
获取飞书API访问令牌
```python
token = get_tenant_token()
```

### read_sheet_data(token, spreadsheet_token, sheet_id)
读取表格数据
```python
data = read_sheet_data(token, SPREADSHEET_TOKEN, SHEET_ID)
# 返回: [[第1行], [第2行], ...]
```

### write_data_to_sheet(token, spreadsheet_token, sheet_id, start_row, data_rows)
写入数据到表格
```python
result = write_data_to_sheet(token, SPREADSHEET_TOKEN, SHEET_ID, 2, [
    ["数据1", "数据2", "数据3"],
    ["数据4", "数据5", "数据6"]
])
```

### clear_sheet_data(token, spreadsheet_token, sheet_id)
清除表格数据（保留表头）
```python
result = clear_sheet_data(token, SPREADSHEET_TOKEN, SHEET_ID)
```

## 实用脚本

### 1. feishu_table_manager.py
多维表格完整管理：创建表格、自定义字段、批量导入、转移所有权

### 2. update_feishu_sheet_correct.py (推荐)
Sheet表格更新：读取、写入、清除、字段映射

### 3. update_feishu_sheet_final.py
优化版：增强错误处理、稳定写入、完整日志

### 4. generate_resumes.py
简历生成工具：批量生成简历并导入表格

### 5. x_ai_hotspot_to_feishu.py
AI热点同步：获取热点数据并自动同步

### 6. create_team_table.py
团队表格创建：创建团队成员表格并导入数据

### 7. 导入飞书表格.py
通用导入工具：支持多种数据源的灵活导入

## 应用场景

### 场景1: 批量导入人员信息
```python
members = [
    {"name": "张三", "role": "销售", "phone": "13800138000"},
    {"name": "李四", "role": "技术", "phone": "13900139000"}
]
rows = [[m["name"], m["role"], m["phone"]] for m in members]
write_data_to_sheet(token, spreadsheet_token, sheet_id, 2, rows)
```

### 场景2: VC专职人员报备
```python
FIELD_ORDER = [
    "序号", "VC合作伙伴名称", "填写人姓名", "填写人角色",
    "VC专职人员姓名", "VC人员岗位角色", "人员类型",
    "业务范围", "简历文件名", "提交日期"
]
# 生成报备数据并写入
```

### 场景3: 数据追加和更新
```python
# 读取现有数据
existing = read_sheet_data(token, spreadsheet_token, sheet_id)
# 追加新数据到末尾
new_row = len(existing) + 1
write_data_to_sheet(token, spreadsheet_token, sheet_id, new_row, [["新数据"]])
```

### 场景4: AI热点数据同步
定时抓取AI热点资讯，自动更新到飞书表格

## API端点

| 功能 | 端点 | 方法 |
|------|------|------|
| 认证 | `/open-apis/auth/v3/tenant_access_token/internal` | POST |
| 读取Sheet | `/open-apis/sheets/v2/spreadsheets/{token}/values/{sheet_id}!A1:Z1000` | GET |
| 写入Sheet | `/open-apis/sheets/v2/spreadsheets/{token}/values` | PUT |
| 创建Bitable | `/open-apis/bitable/v1/apps` | POST |
| 创建字段 | `/open-apis/bitable/v1/apps/{token}/tables/{id}/fields` | POST |
| 导入记录 | `/open-apis/bitable/v1/apps/{token}/tables/{id}/records/batch_create` | POST |
| Wiki节点 | `/open-apis/wiki/v2/spaces/get_node?obj_type=wiki&token={wiki_token}` | GET |

## 注意事项

### 1. 参数获取
- **wiki_token**: 从Wiki URL中获取，格式如 `https://域名.feishu.cn/wiki/{wiki_token}`
- **spreadsheet_token**: 通过Wiki API获取，或从开发者工具中获取
- **sheet_id**: 从浏览器URL的`?sheet=`参数获取，格式类似 `0uvGlM`

### 2. 数据格式
- 所有数据必须是二维数组
- 即使是单行也要用 `[["数据"]]` 格式
- 数组长度要保持一致

### 3. 范围格式
- 使用A1表示法：`{sheet_id}!A1:Z100`
- Sheet ID必须包含在范围中
- 字母列不区分大小写

### 4. API限制
- 需要正确的应用权限
- Tenant token有效期2小时
- 单次写入数据量建议不超过1000行

### 5. 常见错误码
- `0`: 成功
- `90215`: sheet_id不存在或格式错误
- `99991663`: 没有权限访问
- `99991664`: token已过期

## 工作流程

当用户请求操作飞书表格时：

1. **了解需求**
   - 确认操作类型（读取、写入、更新、删除）
   - 获取表格信息（spreadsheet_token, sheet_id）
   - 确认数据格式和字段

2. **配置参数**
   - 设置飞书应用凭证（APP_ID, APP_SECRET）
   - 配置表格标识（SPREADSHEET_TOKEN, SHEET_ID）
   - 准备数据格式

3. **执行操作**
   - 获取访问令牌
   - 根据需求调用相应函数
   - 验证操作结果

4. **结果反馈**
   - 显示操作成功信息
   - 如有错误，提供详细错误信息和解决建议
   - 提供数据验证结果

## 文件清单

```
feishu-sheet-skill/
├── skill.md                           # 本技能文档（必需）
├── README.md                          # 项目说明
├── feishu_sheet_skill.md             # 技能总结（核心）
├── 飞书表格更新指南.md                 # 操作指南
├── feishu_skill_guide.html           # HTML可视化指南
├── wiki_sheet_info.json              # 配置文件示例
│
├── feishu_table_manager.py           # 表格管理脚本
├── create_team_table.py              # 团队表格创建
├── update_feishu_sheet_correct.py    # 数据更新（推荐）
├── update_feishu_sheet_final.py      # 数据更新（优化版）
├── 导入飞书表格.py                    # 通用导入工具
├── generate_resumes.py               # 简历生成工具
└── x_ai_hotspot_to_feishu.py         # AI热点同步
```

## 相关资源

- [飞书开放平台](https://open.feishu.cn/)
- [Sheets API文档](https://open.feishu.cn/document/server-docs/docs/sheets-v3/)
- [Bitable API文档](https://open.feishu.cn/document/server-docs/docs/bitable-v1/)
- [Wiki API文档](https://open.feishu.cn/document/server-docs/docs/wiki-v2/)

## 版本信息

- **版本**: v1.0
- **创建时间**: 2026-02-07
- **作者**: Claude Code & 可晓斌
- **维护者**: DPXJ
- **仓库**: https://github.com/DPXJ/YinSi-xb-feishu_sheet.git

## 许可证

MIT License

---

**使用提示**:
1. 首次使用前，请在飞书开放平台创建应用并获取凭证
2. 确保应用有相应的表格读写权限
3. 建议先在测试表格上验证功能
4. 生产环境使用时注意数据备份
